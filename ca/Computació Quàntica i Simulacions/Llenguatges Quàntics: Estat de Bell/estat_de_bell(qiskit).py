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

from qiskit import QuantumCircuit
# Circuit amb 2 qubits i 2 bits clàssics
qc = QuantumCircuit(2, 2)
qc.h(0)          # Posem el qubit 0 en superposició
qc.cx(0, 1)      # Entrellaçem el qubit 0 amb el qubit 1 (Porta CNOT)
qc.measure([0,1], [0,1]) # Mesurem tots dos
print(qc.draw())