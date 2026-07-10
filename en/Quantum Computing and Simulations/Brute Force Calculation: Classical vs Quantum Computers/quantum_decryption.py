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

import time
import math
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import GroverOperator
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler

# Translator for our reduced 2-bit alphabet. 
# It helps us understand the difference between mathematical abstraction and real hardware output.
def bin_to_text(binary):
    mapa = {'00': 'A', '01': 'B', '10': 'C', '11': 'D'}
    letter1 = mapa.get(binary[0:2], '?')
    letter2 = mapa.get(binary[2:4], '?')
    return letter1 + letter2

# Define the scope of our practical proof of concept. 
# To ensure the physical chip survives the process, we limit it to 4 qubits.
num_qubits = 4
binary_password = "1001"  # This represents the hidden letters C and B

print(f"Starting the quantum proof of concept with {num_qubits} qubits...")

# Build the Oracle. This is where we encode the password within the circuit's structure.
oracle = QuantumCircuit(num_qubits)

# Mark the zeros by applying a NOT (X) gate
for i, bit in enumerate(reversed(binary_password)):
    if bit == '0':
        oracle.x(i)

# Invert the phase to mark the correct combination in the superposition
oracle.h(num_qubits - 1)
oracle.mcx(list(range(num_qubits - 1)), num_qubits - 1)
oracle.h(num_qubits - 1)

# Undo the initial inversion to restore the original state of the qubits
for i, bit in enumerate(reversed(binary_password)):
    if bit == '0':
        oracle.x(i)

operador_grover = GroverOperator(oracle)

# Assemble the main circuit
qc = QuantumCircuit(num_qubits, num_qubits)

# Apply Hadamard gates to place the qubits in superposition and evaluate the entire solution space
qc.h(range(num_qubits))

# In theory, we would perform more iterations to reach 100% certainty. 
# In practice, quantum noise forces us to do only one to prevent information degradation.
iteracions = 1
qc.compose(operador_grover.power(iteracions), inplace=True)
qc.measure(range(num_qubits), range(num_qubits))

print("Connecting to the IBM Quantum environment. This may take a few minutes depending on network queue state.")
servei = QiskitRuntimeService(channel="ibm_quantum")

# Find the physical machine with the shortest waiting queue at this moment
backend = servei.least_busy(operational=True, min_num_qubits=num_qubits, simulator=False)
print(f"Physical processor assigned: {backend.name}")

print("Transpiling the code to translate our logic gates into the chip's native microwave pulses...")
circuit_optimitzat = transpile(qc, backend=backend, optimization_level=3)

print("Sending the experiment to the processing unit...")
sampler = Sampler(mode=backend)

# Start the stopwatch to evaluate the performance of this operation
temps_inici = time.time()

# Execute the circuit 2048 times to gather enough statistics and make the signal stand out above the noise
treball = sampler.run([circuit_optimitzat], shots=2048)
resultat = treball.result()

temps_fi = time.time()
temps_total = round(temps_fi - temps_inici, 2)

# Extract the measurement data taken from the remote laboratory
dades_mesura = resultat[0].data.c.get_counts()

# Identify the most frequently measured quantum state
resultat_guanyador = max(dades_mesura, key=dades_mesura.get)
contrasenya_desxifrada = bin_to_text(resultat_guanyador)
probabilitat = round((dades_mesura[resultat_guanyador] / 2048) * 100, 2)

print("\nFinal results of the experiment:")
print(f"Winning quantum state (in binary): {resultat_guanyador}")
print(f"Decrypted password according to the dictionary: {contrasenya_desxifrada}")
print(f"Confidence level above background noise: {probabilitat}%")
print(f"Resolution time on physical hardware: {temps_total} seconds")
