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

operation CrearEstatBell() : (Result, Result) {
    use (q1, q2) = (Qubit(), Qubit());
    
    H(q1);            // Primer qubit en superposició
    CNOT(q1, q2);     // Entrellaçem q1 amb q2
    
    let m1 = M(q1);   // Mesurem el primer
    let m2 = M(q2);   // Mesurem el segon (sempre donarà el mateix que m1!)
    
    ResetAll([q1, q2]);
    return (m1, m2);
}