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

# Prova de la funcionalitat dels servos

import time
from adafruit_servokit import ServoKit

# Inicialitza el PCA9685 indicant que té 16 canals
kit = ServoKit(channels=16)

def moviment_inicial():

    kit.servo[8].angle = 180
    kit.servo[15].angle = 180
    kit.servo[14].angle = 100
    kit.servo[3].angle = 90

    vermell = moviment_vermell(8)
    time.sleep(1)
    kit.servo[8].angle = 180
    groc = moviment_groc(15)
    time.sleep(1)
    kit.servo[15].angle = 180
    blau = moviment_blau(14)
    time.sleep(1)
    kit.servo[14].angle = 100
    verd = moviment_verd(3)
    kit.servo[3].angle = 90

def moviment_vermell():
    print("Movent servo 100 graus...")
    kit.servo[8].angle = 100
    time.sleep(0.3)
    kit.servo[8].angle = 180

def moviment_groc():
    print("Movent servo groc 130 graus...")
    kit.servo[15].angle = 130
    time.sleep(0.3)
    kit.servo[15].angle = 180

def moviment_blau():
    print("Movent servo blau 180 graus...")
    kit.servo[14].angle = 180
    time.sleep(0.3)
    kit.servo[14].angle = 100

def moviment_verd():
    print("Movent servo 180 graus...")
    kit.servo[3].angle = 180
    time.sleep(0.3)
    kit.servo[3].angle = 90

moviment_vermell()
moviment_groc()
moviment_blau()
moviment_verd()

while True:
    print("Servo: Vermell, Groc, Blau, Verd")
    mov = input("Servo: (v, g, b, ve)/(1, 2, 3, 4): ")
    match mov:
        case "1" | "v":
            moviment_vermell()
        case "2" | "g":
            moviment_groc()
        case "3" | "b":
            moviment_blau()
        case "4" | "ve":
            moviment_verd()