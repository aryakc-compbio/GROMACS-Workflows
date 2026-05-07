import numpy as np
import sys

values = []

filename = sys.argv[1]

with open(filename) as f:
    for line in f:
        if line.startswith(("#", "@")):
            continue

        parts = line.split()

        values.append(float(parts[1]))

print(f"Average SASA: {np.mean(values)}")
print(f"Maximum SASA: {np.max(values)}")
print(f"Minimum SASA: {np.min(values)}")
