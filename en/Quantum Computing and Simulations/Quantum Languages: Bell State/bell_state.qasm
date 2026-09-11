// =============================================================================
// Copyright (c) 2026 Raúl Salas Sahuquillo. All Rights Reserved.
// Distributed under the terms of the Raúl Private License v1.2 (RPL-v1.2).
//
// This software and associated files are part of an external research project.
// Use, study, and adaptation are permitted provided that credit is given to
// the author (Raúl Salas Sahuquillo). External contributions and Pull Requests
// are strictly not accepted.
// For full terms and conditions, see the LICENSE file in the project root.
// =============================================================================

OPENQASM 2.0;
include "qelib1.inc";

qreg q[2]; // Define 2 qubits
creg c[2]; // Define 2 classical bits

h q[0];             // Superposition on the first qubit
cx q[0], q[1];      // Controlled-NOT: creates the entanglement
measure q -> c;     // Joint measurement
