import math
from random import random
import matplotlib.pyplot as plt
initial_atoms = int(input("Enter the initial number of atoms: "))
half_life = float(input("Enter half-life (in seconds): ")) 
total_time = int(input("Enter total simulation time (in seconds): "))
decay_constant = math.log(2) / half_life
decay_prob = 1 - math.exp(-decay_constant)
time_points = []
atom_counts = []
current_atoms = initial_atoms 
for t in range(total_time + 1):
    remaining = initial_atoms * math.exp(-decay_constant * t)
    time_points.append(t)
    atom_counts.append(remaining)
    for _ in range(current_atoms):
        if random.random() < decay_prob:
            current_atoms -= 1

plt.plot(time_points, atom_counts, color="blue", linewidth=2)
plt.title(f"Radioactive Decay (Half-Life = {half_life}s)")
plt.xlabel("Time (seconds)")
plt.ylabel("Remaining Atoms")
plt.grid(True)
plt.show()
