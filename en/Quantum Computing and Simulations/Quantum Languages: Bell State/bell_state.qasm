// -*- coding: utf-8 -*-
// ==============================================================================
// Copyright (c) 2026 Raúl Salas Sahuquillo. All Rights Reserved.
// Distributed under the terms of the Raúl Private License v1.1 (RPL-v1.1).
//
// This software and associated files are part of an external research project.
// Inspection, review, and educational use are permitted. Commercial use,
// independent modifications, or external forks are strictly prohibited without
// prior discussion and explicit written consent from the Copyright Holder.
//
// Contributions must be submitted via Pull Requests to the original repository.
// For full terms and conditions, see the LICENSE file in the project root.
// ==============================================================================


OPENQASM 2.0;
include "qelib1.inc";

qreg q[2]; // Define 2 qubits
creg c[2]; // Define 2 classical bits

h q[0];             // Superposition on the first qubit
cx q[0], q[1];      // Controlled-NOT: creates the entanglement
measure q -> c;     // Joint measurement
