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

"""
Title:   HUMAN LANGUAGE TO NUMERICAL CODES CONVERTER
Author:  Raúl Salas
Date:    2026-01-03
Version: 1.0.0
Description:
    This program converts each letter of a text entered by the user
    to its equivalent ASCII, binary, octal, and hexadecimal values.
    
Change Log:
    v1.0.0 (2025-12-31):
        - Basic implementation of functionality.
"""
text = input("Enter a text: ")
for letter in text:
    ascii_val = ord(letter) # ord() gives the numerical value
    binary = bin(ascii_val)[2:].zfill(8) # bin() converts the number to binary
    # .zfill(8) ensures we always see 8 bits (a complete Byte)
    octal = oct(ascii_val)[2:].zfill(3) # oct() converts the number to octal
    hexadecimal = hex(ascii_val)[2:].zfill(2).upper() # hex() converts the number to hexadecimal
    print(f"Letter: {letter} | ASCII Value: {ascii_val} | Binary: {binary} | Octal: {octal} | Hexadecimal: {hexadecimal}")

"""
Prefixes:
 Hexadecimal: 0x
 Octal: 0o
 Binary: 0b
Examples:
 0x3A = 58
 0o75 = 55
 0b1101 = 13
"""
