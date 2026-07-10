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

import time
from adafruit_servokit import ServoKit

# Initialize the PCA9685 specifying it has 16 channels
kit = ServoKit(channels=16)

def moviment_inicial():

    kit.servo[8].angle = 180
    kit.servo[15].angle = 180
    kit.servo[14].angle = 100
    kit.servo[3].angle = 90

def moviment_vermell(pin):
    print("Moving servo 100 degrees...")
    kit.servo[pin].angle = 100
    time.sleep(0.3)
    kit.servo[pin].angle = 180

def moviment_groc(pin):
    print("Moving yellow servo 130 degrees...")
    kit.servo[pin].angle = 130
    time.sleep(0.3)
    kit.servo[pin].angle = 180

def moviment_blau(pin):
    print("Moving blue servo 180 degrees...")
    kit.servo[pin].angle = 180
    time.sleep(0.3)
    kit.servo[pin].angle = 100

def moviment_verd(pin):
    print("Moving servo 180 degrees...")
    kit.servo[pin].angle = 180
    time.sleep(0.3)
    kit.servo[pin].angle = 90
