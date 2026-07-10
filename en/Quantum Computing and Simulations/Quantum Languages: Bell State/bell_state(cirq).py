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

import cirq

# Choose two qubits on a grid-type processor
q0, q1 = cirq.LineQubit.range(2)
# Create the entanglement algorithm
circuit = cirq.Circuit(
    cirq.H(q0),              # Hadamard gate
    cirq.CNOT(q0, q1),       # CNOT gate to entangle
    cirq.measure(q0, q1, key='result')
)
print(circuit)
