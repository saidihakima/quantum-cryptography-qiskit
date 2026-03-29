from qiskit import QuantumCircuit, Aer, execute
from qiskit.visualization import plot_histogram
import numpy as np

# Création du circuit
qc = QuantumCircuit(3, 2)

# État à téléporter (|ψ⟩)
qc.ry(np.pi/4, 0)

# Création de l'intrication
qc.h(1)
qc.cx(1, 2)

# Opérations d'Alice
qc.cx(0, 1)
qc.h(0)

# Mesures
qc.measure(0, 0)
qc.measure(1, 1)

# Corrections chez Bob
qc.cx(1, 2)
qc.cz(0, 2)

# Simulation
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1024)
result = job.result()

plot_histogram(result.get_counts())
