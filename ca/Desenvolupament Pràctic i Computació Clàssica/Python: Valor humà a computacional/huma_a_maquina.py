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
Títol:   CONVERSOR LLENGUATGE HUMÀ A CODIS NUMÈRICS
Autor:    Raúl Salas
Data:    2026-01-03
Versió:  1.0.0
Descripció:
    Aquest programa converteix cada lletra d'un text introduït per l'usuari
    als seus equivalents en valors ASCII, binari, octal i hexadecimal.
    
Historial de canvis:
    v1.0.0 (2025-12-31):
        - Implementació bàsica de la funcionalitat.
"""
text = input("Introdueix un text: ")
for lletra in text:
    valor_ascii = ord(lletra) # ord() dona el valor numèric
    binari = bin(valor_ascii)[2:].zfill(8) # bin() converteix el número a binari
    # .zfill(8) assegura que sempre veiem 8 bits (un Byte complet)
    octal = oct(valor_ascii)[2:].zfill(3) # oct() converteix el número a octal
    hexadecimal = hex(valor_ascii)[2:].zfill(2).upper() # hex() converteix el número a hexadecimal
    print(f"Lletra: {lletra} | Valor ASCII: {valor_ascii} | Binari: {binari} | Octal: {octal} | Hexadecimal: {hexadecimal}")

"""
Prefixos:
 Hexadecimal: 0x
 Octal: 0o
 Binari: 0b
Exemples:
 0x3A = 58
 0o75 = 55
 0b1101 = 13
"""

