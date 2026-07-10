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
SIMON SENZILL

Versió simple del joc del Simon. Una càmera mira 4 botons de colors
(Vermell, Groc, Blau, Verd) i avisa quan un s'encén. Després el
braç de servos repeteix la seqüència.

Aquesta versió NO es pot configurar: les àrees (quadrats), la calibració
i els paràmetres ja venen posats en el codi. Només cal executar-la.
"""

from flask import Flask, render_template, Response, jsonify # jsonify pren un diccionari de Python i el converteix automàticament a aquest format JSON
from picamera2 import Picamera2
import sys
import os
import cv2 # permet analitzar el que veu la càmera i decidir si un botó està encès o no
import time
import threading # llibreria que permet executar programes en paral·lel
import numpy as np
import RPi.GPIO as GPIO
from Simon.servo import (moviment_vermell, moviment_groc, moviment_blau,
                   moviment_verd, moviment_inicial)


# DADES FIXES
COLORS = ["Vermell", "Groc", "Blau", "Verd"]

# Botons físics 
PIN_BOTO_RESET = 17        # reiniciar seqüència
PIN_BOTO_ACTUAR = 27       # actuar servos
PIN_BOTO_APRENENTATGE = 22 # recalibra

# Quin servo (pin) mou cada color
PINS = {     
    "Vermell": 8,     
    "Groc": 15,     
    "Blau": 14,     
    "Verd": 3, 
}

# Quina funció mou cada color
MOVIMENTS = {
    "Vermell": moviment_vermell,
    "Groc": moviment_groc,
    "Blau": moviment_blau,
    "Verd": moviment_verd,
}

# Paràmetres de detecció (abans s'ajustaven amb lliscadors)
brillantor_extra = 37.0   # un píxel compta si la seva brillantor supera la de repòs en això
fraccio_on = 0.34         # el botó s'encén si brilla més d'aquest % del quadrat
fraccio_off = 0.09        # el botó s'apaga en baixar d'aquest %
min_apagat = 0.02         # segons que ha de seguir baix per donar-lo per apagat

# Quadrats (àrees) de cada botó, en la imatge de 640x480
ROIS = {
  "Vermell": {
    "x": 374,
    "y": 274,
    "w": 24,
    "h": 23
  },
  "Groc": {
    "x": 244,
    "y": 158,
    "w": 23,
    "h": 24
  },
  "Blau": {
    "x": 270,
    "y": 280,
    "w": 21,
    "h": 31
  },
  "Verd": {
    "x": 368,
    "y": 142,
    "w": 26,
    "h": 36
  }
}

# Calibració de cada botó apagat (brillantor de repòs i el seu color)
REFERENCIES = {
    "Vermell":  {"brillantor_base": 105.565, "color_bgr": [11, 4, 105]},
    "Groc":     {"brillantor_base": 159.141, "color_bgr": [34, 152, 158]},
    "Blau":     {"brillantor_base": 126.133, "color_bgr": [126, 43, 8]},
    "Verd":     {"brillantor_base":  42.789, "color_bgr": [33, 39, 16]},
}


# Per a cada color si està encès i des de quan està baix
deteccio = {}
for color in COLORS:
    deteccio[color] = {"ences": False, "baix_des_de": None} 
"""
deteccio = {
    "Vermell":  {"ences": False, "baix_des_de": None},
    "Groc":     {"ences": False, "baix_des_de": None},
    "Blau":     {"ences": False, "baix_des_de": None},
    "Verd":     {"ences": False, "baix_des_de": None},
}
"""

# La seqüència que repeteix el braç i l'últim color vist
sequencia = []
ultim_color = None

bloqueig_servos = False  # True quan el braç es mou (parem de llegir)
lock = threading.Lock()  # perquè la web i el vídeo no toquin les dades alhora

moviment_inicial() # Els servos es col·loquen en la seva posició de repòs

app = Flask(__name__)

cam = Picamera2()
cam.configure(cam.create_preview_configuration(main={"size": (640, 480)})) # triar el mode i la resolució
cam.start()


def fixar_exposicio_camara():
    # Congela la llum de la càmera perquè la brillantor no canviï sola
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
    print("Càmera a punt (llum fixada).")


# LECTURA DELS COLORS
def brillantor_de(retall_bgr):
    # Retorna la brillantor (canal V de HSV) de cada píxel del retall
    return cv2.cvtColor(retall_bgr, cv2.COLOR_BGR2HSV)[:, :, 2]


def retallar_zona(frame_bgr, roi):
    # Retorna el tros d'imatge dins del quadrat i les seves coordenades
    alt, ample = frame_bgr.shape[:2]
    x = max(0, min(roi["x"], ample - 1))
    y = max(0, min(roi["y"], alt - 1))
    w = max(1, min(roi["w"], ample - x))
    h = max(1, min(roi["h"], alt - y))
    return x, y, w, h, frame_bgr[y:y + h, x:x + w]


def detectar(frame_bgr, ara):
    # Mira els 4 quadrats i decideix si estan encesos. Retorna les dades de cada quadrat per dibuixar-los.
    global ultim_color
    dades_quadrats = {}

    for color in COLORS:
        roi = ROIS[color]
        ref = REFERENCIES[color]
        # Retalla la zona del botó de la imatge completa i guardem les seves coordenades
        # (x, y = cantonada superior esquerra; w, h = ample i alt del quadrat)
        x, y, w, h, retall_bgr = retallar_zona(frame_bgr, ROIS[color])

        # Quina part del quadrat brilla més que en repòs
        brillantor = brillantor_de(retall_bgr)
        llindar = ref["brillantor_base"] + brillantor_extra
        fraccio = float(np.count_nonzero(brillantor > llindar) / brillantor.size)
        est = deteccio[color]

        # Si el braç s'està movent, no llegeix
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

    # L'últim color és el botó encès ara (el de més brillantor si n'hi ha diversos)
    if not bloqueig_servos:
        encesos = []
        for c in COLORS:
            if dades_quadrats[c]["ences"]:
                encesos.append((c, dades_quadrats[c]["fraccio"]))
        if encesos:
            color_top = max(encesos, key=lambda cf: cf[1])[0]
            if ultim_color != color_top:
                ultim_color = color_top
                print("Vist:", color_top)

    return dades_quadrats


def dibuixar_quadrat(imatge, color, dades):
    # Pinta el requadre i el nom amb el % d'il·luminació
    r = dades["roi"]
    x, y, w, h = r["x"], r["y"], r["w"], r["h"]
    if dades["ences"]:
        color_linia = tuple(dades["color_bgr"]) # Una tupla és una llista de valors agrupats en ordre que no es pot modificar un cop creada
        gruix = 3
    else:
        color_linia = (255, 255, 255)
        gruix = 1
    cv2.rectangle(imatge, (x, y), (x + w, y + h), color_linia, gruix)
    etiqueta = color + " " + str(int(dades["fraccio"] * 100)) + "%"
    # Escriu el nom del color i el seu percentatge d'il·luminació just a sobre del quadrat
    # Els paràmetres indiquen: imatge on escriure, text, posició (x, y-5 perquè quedi
    # a sobre de la vora), tipus de lletra, mida, color i gruix del traç
    cv2.putText(imatge, etiqueta, (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color_linia, 1)


def generar_frames():
    # Captura, detecta, dibuixa i envia la imatge al navegador
    while True:
        try:
            frame = cam.capture_array()
            if frame is None:
                continue
            frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

            with lock:
                dades_quadrats = detectar(frame_bgr, time.time()) # time.time són els segons que han passat des de l'1 de gener de 1970

            # Fons negre i només es veuen els 4 quadrats
            imatge = np.zeros_like(frame_bgr)
            for dades in dades_quadrats.values():
                r = dades["roi"]
                # Copia el tros d'imatge original (el botó real) sobre el fons negre, usant les coordenades del quadrat per saber exactament on enganxar-ho
                imatge[r["y"]:r["y"] + r["h"], r["x"]:r["x"] + r["w"]] = \
                    frame_bgr[r["y"]:r["y"] + r["h"], r["x"]:r["x"] + r["w"]]

            for color, dades in dades_quadrats.items():
                dibuixar_quadrat(imatge, color, dades)

            ok, jpeg = cv2.imencode('.jpg', imatge, [cv2.IMWRITE_JPEG_QUALITY, 70])
            if not ok:
                continue
            # Envia la imatge al navegador com una seqüència contínua de fotogrames (cada imatge reemplaça l'anterior sense recarregar la pàgina)
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + jpeg.tobytes() + b'\r\n')
        except Exception as e:
            print("Error en la imatge:", e)
            break


# MOURE ELS SERVOS
def executar_sequencia_servos(sequencia_objectiu):
    global bloqueig_servos, ultim_color
    bloqueig_servos = True
    print("El braç repetirà:", sequencia_objectiu)
    try:
        time.sleep(0.8)
        for color in sequencia_objectiu:
            # Crida a la funció de moviment que correspon a aquest color passant-li el número de pin del servo que s'ha de moure
            MOVIMENTS[color](PINS[color])
            time.sleep(0.6)
        print("El braç ha acabat.")
    except Exception as e:
        print("Error en moure els servos:", e)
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
    # Li diu al navegador que aquesta ruta no retorna una pàgina normal sinó un flux continu d'imatges, que és com funciona un vídeo en viu
    return Response(generar_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/get_estat')
def get_estat():
    with lock:
        return jsonify(
            sequencia = list(sequencia),       # La llista de colors acumulats fins ara ["Vermell", "Blau", "Verd"]
            ultim     = ultim_color,           # L'últim color que la càmera ha vist encès, "Blau"
            total     = len(sequencia),        # Quants colors hi ha a la seqüència, 3
            movent    = bloqueig_servos,       # si el braç s'està movent ara mateix (True o False)
        )


# ACCIONS 
def accio_actuar():
    # Afegeix l'últim color vist a la seqüència i mana al braç repetir-la
    global ultim_color
    if bloqueig_servos:
        return "El braç ja s'està movent..."
    with lock:
        if ultim_color is not None:
            sequencia.append(ultim_color)
            ultim_color = None
        copia = list(sequencia)
    if not copia:
        return "Encara no s'ha vist cap color"
    threading.Thread(target=executar_sequencia_servos,
                     args=(copia,), daemon=True).start()
    return "Braç executant: " + " - ".join(copia)


def accio_reset():
    # Esborra la seqüència per començar de nou
    global ultim_color
    with lock:
        sequencia.clear()
        ultim_color = None
        for color in COLORS:
            deteccio[color]["ences"] = False
            deteccio[color]["baix_des_de"] = None
    return "Joc reiniciat"


def accio_aprenentatge():
    frame = cam.capture_array()
    if frame is None:
        return "No s'ha pogut llegir la càmera"
    frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
    with lock:
        for color in COLORS:
            # Retalla la zona del botó de la imatge actual per llegir la seva brillantor real en aquest moment
            x, y, w, h, retall_bgr = retallar_zona(frame_bgr, ROIS[color])
            brillantor = brillantor_de(retall_bgr)
            # La brillantor de repòs passa a ser la més alta actual: ara marca 0%
            REFERENCIES[color]["brillantor_base"] = float(brillantor.max())
            deteccio[color]["ences"] = False
            deteccio[color]["baix_des_de"] = None
    print("Aprenentatge: colors recalibrats al 0%")
    return "Colors recalibrats al 0%"


# BOTONS FÍSICS (GPIO)
def configurar_botons():
    # Mode BCM i entrades amb resistència a massa (pulsat = HIGH), com prueba-boton.py
    GPIO.setmode(GPIO.BCM)
    for pin in (PIN_BOTO_RESET, PIN_BOTO_ACTUAR, PIN_BOTO_APRENENTATGE):
        GPIO.setup(pin, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)


def vigilar_botons():
    # Llegeix els botons i llança la seva acció una sola vegada per pulsació (flanc de pujada)
    accions = (
        # Relacionem cada pin físic amb la funció que s'ha d'executar en prémer-lo:
        (PIN_BOTO_RESET, accio_reset),               # el botó del pin 17 reinicia el joc
        (PIN_BOTO_ACTUAR, accio_actuar),             # el botó del pin 27 mou el braç
        (PIN_BOTO_APRENENTATGE, accio_aprenentatge), # el botó del pin 22 recalibra els colors
    )
    estat_previ = {} # Crea un diccionari buit on es guarda l'estat de cada botó

    for pin, _ in accions:
    # Recorre la llista d'accions per treure el número de pin de cada botó
        estat_previ[pin] = False # Afegeix aquest pin al diccionari amb False, indicant que de moment no està pulsat
    
    while True: # Recorre els tres botons un per un en cada volta del bucle
        for pin, accio in accions:
            pulsat = GPIO.input(pin) == GPIO.HIGH # Llegeix l'estat elèctric del pin. HIGH/LOW
            if pulsat and not estat_previ[pin]: # Només actua si el botó està pulsat ARA i NO ho estava abans
                try:
                    print(accio())
                except Exception as e:
                    print("Error en botó", pin, ":", e)
            estat_previ[pin] = pulsat # Guarda l'estat actual del botó per comparar-lo en la propera volta
        time.sleep(0.05)


# PÀGINES QUE LLANCEN LES ACCIONS
@app.route('/actuar', methods=['POST'])
def actuar():
    return jsonify({"status": accio_actuar()})


@app.route('/reset_patro', methods=['POST'])
def reset_patro():
    return jsonify({"status": accio_reset()})


# ARRENCADA DEL PROGRAMA
if __name__ == '__main__':
    fixar_exposicio_camara()
    configurar_botons()
    # Llança la funció que vigila els botons físics en un fil separat (en paral·lel), de manera que no bloqueja la resta del programa. daemon=True tanca automàticament quan el programa principal acaba
    threading.Thread(target=vigilar_botons, daemon=True).start()
    print("Botons físics a punt (reset, actuar, aprenentatge).")
    print("Sistema a punt: http://0.0.0.0:5000")
    try:
        app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False, threaded=True)
    finally:
        GPIO.cleanup()