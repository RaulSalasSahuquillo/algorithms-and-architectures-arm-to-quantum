# -*- coding: utf-8 -*-
# ==============================================================================
# Copyright (c) 2026 Raúl Salas Sahuquillo. All Rights Reserved.
# Distributed under the terms of the Raúl Private License v1.1 (RPL-v1.1).
#
# This software and associated files are part of an external research project.
# Inspection, review, and educational use are permitted. Commercial use,
# independent modifications, or external forks are strictly prohibited without
# prior discussion and explicit written consent from the Copyright Holder.
#
# Contributions must be submitted via Pull Requests to the original repository.
# For full terms and conditions, see the LICENSE file in the project root.
# ==============================================================================

"""
SIMPLE SIMON

Simple version of the Simon game. A camera looks at 4 colored buttons
(Red, Yellow, Blue, Green) and alerts when one lights up. Then the
servo arm repeats the sequence.

This version is NOT configurable: the areas (squares), calibration,
and parameters are already hardcoded. It only needs to be run.
"""

from flask import Flask, render_template, Response, jsonify # jsonify takes a Python dictionary and automatically converts it to JSON format
from picamera2 import Picamera2
import sys
import os
import cv2 # allows analyzing what the camera sees and deciding if a button is on or not
import time
import threading # library that allows running programs in parallel
import numpy as np
import RPi.GPIO as GPIO
from Simon.servo import (moviment_vermell, moviment_groc, moviment_blau,
                   moviment_verd, moviment_inicial)


# FIXED DATA
COLORS = ["Red", "Yellow", "Blue", "Green"]

# Physical buttons 
PIN_BOTO_RESET = 17        # reset sequence
PIN_BOTO_ACTUAR = 27       # actuate servos
PIN_BOTO_APRENENTATGE = 22 # recalibrate

# Which servo (pin) moves each color
PINS = {     
    "Red": 8,     
    "Yellow": 15,     
    "Blue": 14,     
    "Green": 3, 
}

# Which function moves each color
MOVIMENTS = {
    "Red": moviment_vermell,
    "Yellow": moviment_groc,
    "Blue": moviment_blau,
    "Green": moviment_verd,
}

# Detection parameters (previously adjusted with sliders)
brillantor_extra = 37.0   # a pixel counts if its brightness exceeds the idle state by this much
fraccio_on = 0.34         # the button turns on if it shines more than this % of the square
fraccio_off = 0.09        # the button turns off when dropping below this %
min_apagat = 0.02         # seconds it must remain low to be considered off

# Squares (areas) of each button in the 640x480 image
ROIS = {
  "Red": {
    "x": 374,
    "y": 274,
    "w": 24,
    "h": 23
  },
  "Yellow": {
    "x": 244,
    "y": 158,
    "w": 23,
    "h": 24
  },
  "Blue": {
    "x": 270,
    "y": 280,
    "w": 21,
    "h": 31
  },
  "Green": {
    "x": 368,
    "y": 142,
    "w": 26,
    "h": 36
  }
}

# Calibration of each turned-off button (idle brightness and its BGR color)
REFERENCIES = {
    "Red":     {"brillantor_base": 105.565, "color_bgr": [11, 4, 105]},
    "Yellow":  {"brillantor_base": 159.141, "color_bgr": [34, 152, 158]},
    "Blue":    {"brillantor_base": 126.133, "color_bgr": [126, 43, 8]},
    "Green":   {"brillantor_base":  42.789, "color_bgr": [33, 39, 16]},
}


# For each color, check if it is turned on and since when it has been low
deteccio = {}
for color in COLORS:
    deteccio[color] = {"ences": False, "baix_des_de": None} 

# The sequence repeated by the arm and the last color seen
sequencia = []
ultim_color = None

bloqueig_servos = False  # True when the arm moves (we stop reading)
lock = threading.Lock()  # so the web and video feeds do not modify data at the same time

moviment_inicial() # Servos move to their idle/resting position

app = Flask(__name__)

cam = Picamera2()
cam.configure(cam.create_preview_configuration(main={"size": (640, 480)})) # choose mode and resolution
cam.start()


def fixar_exposicio_camara():
    # Freeze camera exposure settings so brightness doesn't change automatically
    time.sleep(1)
    mesures = cam.capture_metadata()
    cam.set_controls({
        "AeEnable": False,
        "AwbEnable": False,
        "ExposureTime": mesures.get("ExposureTime", 10000),
        "AnalogueGain": mesures.get("AnalogueGain", 1.0),
        "ColourGains": mesures.get("ColourGains", (1.5, 1.5)),
    })
    time.sleep(0.5)
    print("Camera ready (exposure locked).")


# COLOR READING
def brillantor_de(retall_bgr):
    # Returns brightness (V channel of HSV) of each pixel in the crop
    return cv2.cvtColor(retall_bgr, cv2.COLOR_BGR2HSV)[:, :, 2]


def retallar_zona(frame_bgr, roi):
    # Returns the image crop inside the square and its coordinates
    alt, ample = frame_bgr.shape[:2]
    x = max(0, min(roi["x"], ample - 1))
    y = max(0, min(roi["y"], alt - 1))
    w = max(1, min(roi["w"], ample - x))
    h = max(1, min(roi["h"], alt - y))
    return x, y, w, h, frame_bgr[y:y + h, x:x + w]


def detectar(frame_bgr, ara):
    # Looks at the 4 squares and decides if they are on. Returns data for each square to draw them.
    global ultim_color
    dades_quadrats = {}

    for color in COLORS:
        roi = ROIS[color]
        ref = REFERENCIES[color]
        # Crop the button area from the full image and save its coordinates
        # (x, y = top-left corner; w, h = width and height of the square)
        x, y, w, h, retall_bgr = retallar_zona(frame_bgr, ROIS[color])

        # What part of the square is brighter than in idle state
        brillantor = brillantor_de(retall_bgr)
        llindar = ref["brillantor_base"] + brillantor_extra
        fraccio = float(np.count_nonzero(brillantor > llindar) / brillantor.size)
        est = deteccio[color]

        # If the arm is moving, do not read
        if bloqueig_servos:
            est["ences"] = False
            est["baix_des_de"] = None
        else:
            if fraccio >= fraccio_on:
                est["baix_des_de"] = None
                est["ences"] = True
            elif fraccio < fraccio_off:
                if est["baix_des_de"] is None:
                    est["baix_des_de"] = ara
                if est["ences"] and (ara - est["baix_des_de"]) >= min_apagat:
                    est["ences"] = False
            else:
                est["baix_des_de"] = None

        dades_quadrats[color] = {
            "roi": {"x": x, "y": y, "w": w, "h": h},
            "color_bgr": ref["color_bgr"],
            "fraccio": fraccio,
            "ences": est["ences"],
        }

    # The last color is the button turned on now (the brightest if multiple are on)
    if not bloqueig_servos:
        encesos = []
        for c in COLORS:
            if dades_quadrats[c]["ences"]:
                encesos.append((c, dades_quadrats[c]["fraccio"]))
        if encesos:
            color_top = max(encesos, key=lambda cf: cf[1])[0]
            if ultim_color != color_top:
                ultim_color = color_top
                print("Seen:", color_top)

    return dades_quadrats


def dibuixar_quadrat(imatge, color, dades):
    # Paints the frame and the name with the % illumination
    r = dades["roi"]
    x, y, w, h = r["x"], r["y"], r["w"], r["h"]
    if dades["ences"]:
        color_linia = tuple(dades["color_bgr"]) # A tuple is an ordered group of immutable values
        gruix = 3
    else:
        color_linia = (255, 255, 255)
        gruix = 1
    cv2.rectangle(imatge, (x, y), (x + w, y + h), color_linia, gruix)
    etiqueta = color + " " + str(int(dades["fraccio"] * 100)) + "%"
    # Writes the name of the color and its illumination percentage just above the square
    # Parameters: image to write on, text, position (x, y-5), font, scale, color, and thickness
    cv2.putText(imatge, etiqueta, (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color_linia, 1)


def generar_frames():
    # Captures, detects, draws, and sends the image to the browser
    while True:
        try:
            frame = cam.capture_array()
            if frame is None:
                continue
            frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

            with lock:
                dades_quadrats = detectar(frame_bgr, time.time()) # time.time gives seconds since Jan 1, 1970

            # Black background showing only the 4 squares
            imatge = np.zeros_like(frame_bgr)
            for dades in dades_quadrats.values():
                r = dades["roi"]
                # Copies the crop of the original image onto the black background using the coordinates
                imatge[r["y"]:r["y"] + r["h"], r["x"]:r["x"] + r["w"]] = \
                    frame_bgr[r["y"]:r["y"] + r["h"], r["x"]:r["x"] + r["w"]]

            for color, dades in dades_quadrats.items():
                dibuixar_quadrat(imatge, color, dades)

            ok, jpeg = cv2.imencode('.jpg', imatge, [cv2.IMWRITE_JPEG_QUALITY, 70])
            if not ok:
                continue
            # Sends the image to the browser as a continuous multipart stream
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + jpeg.tobytes() + b'\r\n')
        except Exception as e:
            print("Error in image processing:", e)
            break


# MOVE SERVOS
def executar_sequencia_servos(sequencia_objectiu):
    global bloqueig_servos, ultim_color
    bloqueig_servos = True
    print("The arm will repeat:", sequencia_objectiu)
    try:
        time.sleep(0.8)
        for color in sequencia_objectiu:
            # Calls the movement function corresponding to the color, passing the servo pin
            MOVIMENTS[color](PINS[color])
            time.sleep(0.6)
        print("The arm has finished.")
    except Exception as e:
        print("Error moving servos:", e)
    finally:
        with lock:
            for color in COLORS:
                deteccio[color]["ences"] = False
                deteccio[color]["baix_des_de"] = None
            ultim_color = None
        bloqueig_servos = False


# WEB
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/video_feed')
def video_feed():
    # Tells the browser that this route returns a continuous live video feed
    return Response(generar_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/get_estat')
def get_estat():
    with lock:
        return jsonify(
            sequencia = list(sequencia),       # List of colors accumulated: e.g. ["Red", "Blue", "Green"]
            ultim     = ultim_color,           # Last color seen turned on by camera: e.g. "Blue"
            total     = len(sequencia),        # Length of sequence
            movent    = bloqueig_servos,       # True if the arm is moving
        )


# ACTIONS 
def accio_actuar():
    # Adds the last color seen to the sequence and commands the arm to repeat it
    global ultim_color
    if bloqueig_servos:
        return "The arm is already moving..."
    with lock:
        if ultim_color is not None:
            sequencia.append(ultim_color)
            ultim_color = None
        copia = list(sequencia)
    if not copia:
        return "No color has been seen yet"
    threading.Thread(target=executar_sequencia_servos,
                     args=(copia,), daemon=True).start()
    return "Arm executing: " + " - ".join(copia)


def accio_reset():
    # Clears the sequence to start over
    global ultim_color
    with lock:
        sequencia.clear()
        ultim_color = None
        for color in COLORS:
            deteccio[color]["ences"] = False
            deteccio[color]["baix_des_de"] = None
    return "Game restarted"


def accio_aprenentatge():
    frame = cam.capture_array()
    if frame is None:
        return "Could not read camera"
    frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
    with lock:
        for color in COLORS:
            # Crop the button area from the current frame to read its actual brightness
            x, y, w, h, retall_bgr = retallar_zona(frame_bgr, ROIS[color])
            brillantor = brillantor_de(retall_bgr)
            # Ambient reference brightness becomes the current max (sets it as the new 0%)
            REFERENCIES[color]["brillantor_base"] = float(brillantor.max())
            deteccio[color]["ences"] = False
            deteccio[color]["baix_des_de"] = None
    print("Learning: colors recalibrated to 0%")
    return "Colors recalibrated to 0%"


# PHYSICAL BUTTONS (GPIO)
def configurar_botons():
    # BCM mode and inputs with pull-down resistors (pressed = HIGH)
    GPIO.setmode(GPIO.BCM)
    for pin in (PIN_BOTO_RESET, PIN_BOTO_ACTUAR, PIN_BOTO_APRENENTATGE):
        GPIO.setup(pin, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)


def vigilar_botons():
    # Reads buttons and triggers their actions once per press (rising edge)
    accions = (
        (PIN_BOTO_RESET, accio_reset),               # pin 17 button restarts the game
        (PIN_BOTO_ACTUAR, accio_actuar),             # pin 27 button moves the arm
        (PIN_BOTO_APRENENTATGE, accio_aprenentatge), # pin 22 button recalibrates the ambient lighting
    )
    estat_previ = {}

    for pin, _ in accions:
        estat_previ[pin] = False
    
    while True:
        for pin, accio in accions:
            pulsat = GPIO.input(pin) == GPIO.HIGH
            if pulsat and not estat_previ[pin]:
                try:
                    print(accio())
                except Exception as e:
                    print("Error in button", pin, ":", e)
            estat_previ[pin] = pulsat
        time.sleep(0.05)


# ROUTES LAUNCHING THE ACTIONS
@app.route('/actuar', methods=['POST'])
def actuar():
    return jsonify({"status": accio_actuar()})


@app.route('/reset_patro', methods=['POST'])
def reset_patro():
    return jsonify({"status": accio_reset()})


# MAIN APP START
if __name__ == '__main__':
    fixar_exposicio_camara()
    configurar_botons()
    # Runs the physical button monitor in a daemon thread so it doesn't block Flask
    threading.Thread(target=vigilar_botons, daemon=True).start()
    print("Physical buttons ready (reset, act, learn).")
    print("System ready: http://0.0.0.0:5000")
    try:
        app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False, threaded=True)
    finally:
        GPIO.cleanup()
