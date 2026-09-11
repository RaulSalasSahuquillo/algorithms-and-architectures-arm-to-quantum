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
