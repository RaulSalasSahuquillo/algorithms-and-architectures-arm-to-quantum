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

import time
import math
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import GroverOperator
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler

# Traductor del nostre alfabet reduït de 2 bits. 
# Ens serveix per entendre la diferència entre l'abstracció matemàtica i l'output real.
def bin_a_text(binari):
    mapa = {'00': 'A', '01': 'B', '10': 'C', '11': 'D'}
    letra1 = mapa.get(binari[0:2], '?')
    letra2 = mapa.get(binari[2:4], '?')
    return letra1 + letra2

# Definim l'abast de la nostra prova pràctica. 
# Per assegurar que el xip físic sobreviu al procés, ens limitem a 4 qúbits.
num_qubits = 4
contrasenya_binaria = "1001"  # Això representa les lletres C i B amagades

print(f"Iniciant la prova de concepte quàntica amb {num_qubits} qúbits...")

# Construïm l'Oracle. És la part on codifiquem la contrasenya dins la mateixa estructura del circuit.
oracle = QuantumCircuit(num_qubits)

# Marquem els zeros aplicant una porta NOT (X)
for i, bit in enumerate(reversed(contrasenya_binaria)):
    if bit == '0':
        oracle.x(i)

# Invertim la fase per marcar la combinació correcta en la superposició
oracle.h(num_qubits - 1)
oracle.mcx(list(range(num_qubits - 1)), num_qubits - 1)
oracle.h(num_qubits - 1)

# Desfem la inversió inicial per restaurar l'estat original dels qúbits
for i, bit in enumerate(reversed(contrasenya_binaria)):
    if bit == '0':
        oracle.x(i)

operador_grover = GroverOperator(oracle)

# Acoblem el circuit principal
qc = QuantumCircuit(num_qubits, num_qubits)

# Apliquem portes Hadamard per posar els qúbits en superposició i avaluar tot l'espai de solucions
qc.h(range(num_qubits))

# A la teoria faríem més iteracions per arribar al 100% de certesa. 
# A la pràctica, el soroll quàntic ens obliga a fer-ne només una per evitar que la informació es degradi.
iteracions = 1
qc.compose(operador_grover.power(iteracions), inplace=True)
qc.measure(range(num_qubits), range(num_qubits))

print("Connectant amb l'entorn d'IBM Quantum. Pot tardar uns minuts depenent de l'estat de la xarxa.")
servei = QiskitRuntimeService(channel="ibm_quantum")

# Busquem la màquina física que tingui menys cua d'espera en aquest moment
backend = servei.least_busy(operational=True, min_num_qubits=num_qubits, simulator=False)
print(f"S'ha assignat el processador físic: {backend.name}")

print("Transpilant el codi per traduir les nostres portes lògiques als polsos de microones natius del xip...")
circuit_optimitzat = transpile(qc, backend=backend, optimization_level=3)

print("Enviant l'experiment a la unitat de processament...")
sampler = Sampler(mode=backend)

# Engeguem el cronòmetre per avaluar el rendiment d'aquesta operació
temps_inici = time.time()

# Executem el circuit 2048 vegades per recollir prou estadístiques i fer destacar el senyal per sobre del soroll
treball = sampler.run([circuit_optimitzat], shots=2048)
resultat = treball.result()

temps_fi = time.time()
temps_total = round(temps_fi - temps_inici, 2)

# Extraiem les dades de les mesures preses al laboratori remot
dades_mesura = resultat[0].data.c.get_counts()

# Identifiquem l'estat quàntic que més vegades s'ha mesurat
resultat_guanyador = max(dades_mesura, key=dades_mesura.get)
contrasenya_desxifrada = bin_a_text(resultat_guanyador)
probabilitat = round((dades_mesura[resultat_guanyador] / 2048) * 100, 2)

print("\nResultats finals de l'experiment:")
print(f"Estat quàntic guanyador (en binari): {resultat_guanyador}")
print(f"Contrasenya desxifrada segons el diccionari: {contrasenya_desxifrada}")
print(f"Nivell de confiança sobre el soroll de fons: {probabilitat}%")
print(f"Temps de resolució al maquinari físic: {temps_total} segons")

