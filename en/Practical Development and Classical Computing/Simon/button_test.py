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

import RPi.GPIO as GPIO
import time


GPIO.setmode(GPIO.BCM)
GPIO.setup(27, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)


try:
    while True:
        if GPIO.input(27):
            print("Button pressed")
        time.sleep(0.1)
except KeyboardInterrupt:
    pass
finally:
    GPIO.cleanup()
