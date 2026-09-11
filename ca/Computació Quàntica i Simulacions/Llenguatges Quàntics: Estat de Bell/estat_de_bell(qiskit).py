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

from qiskit import QuantumCircuit
# Circuit amb 2 qubits i 2 bits clàssics
qc = QuantumCircuit(2, 2)
qc.h(0)          # Posem el qubit 0 en superposició
qc.cx(0, 1)      # Entrellaçem el qubit 0 amb el qubit 1 (Porta CNOT)
qc.measure([0,1], [0,1]) # Mesurem tots dos
print(qc.draw())
