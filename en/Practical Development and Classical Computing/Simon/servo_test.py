# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2026 Raúl Salas Sahuquillo. All Rights Reserved.
# Distributed under the terms of the Raúl Private License v1.2 (RPL-v1.2).
#
# This software and associated files are part of an external research project.
# Use, study, and adaptation are permitted provided that credit is given to
# the author (Raúl Salas Sahuquillo). External contributions and Pull Requests
# are strictly not accepted.
# For full terms and conditions, see the LICENSE file in the project root.
# =============================================================================

# Test of servo functionality

import time
from adafruit_servokit import ServoKit

# Initialize the PCA9685 specifying it has 16 channels
kit = ServoKit(channels=16)

def moviment_inicial():

    kit.servo[8].angle = 180
    kit.servo[15].angle = 180
    kit.servo[14].angle = 100
    kit.servo[3].angle = 90

    moviment_vermell()
    time.sleep(1)
    kit.servo[8].angle = 180
    moviment_groc()
    time.sleep(1)
    kit.servo[15].angle = 180
    moviment_blau()
    time.sleep(1)
    kit.servo[14].angle = 100
    moviment_verd()
    kit.servo[3].angle = 90

def moviment_vermell():
    print("Moving servo 100 degrees...")
    kit.servo[8].angle = 100
    time.sleep(0.3)
    kit.servo[8].angle = 180

def moviment_groc():
    print("Moving yellow servo 130 degrees...")
    kit.servo[15].angle = 130
    time.sleep(0.3)
    kit.servo[15].angle = 180

def moviment_blau():
    print("Moving blue servo 180 degrees...")
    kit.servo[14].angle = 180
    time.sleep(0.3)
    kit.servo[14].angle = 100

def moviment_verd():
    print("Moving servo 180 degrees...")
    kit.servo[3].angle = 180
    time.sleep(0.3)
    kit.servo[3].angle = 90

moviment_vermell()
moviment_groc()
moviment_blau()
moviment_verd()

while True:
    print("Servo: Red, Yellow, Blue, Green")
    mov = input("Servo: (r, y, b, g)/(1, 2, 3, 4): ")
    match mov:
        case "1" | "r":
            moviment_vermell()
        case "2" | "y":
            moviment_groc()
        case "3" | "b":
            moviment_blau()
        case "4" | "g":
            moviment_verd()
