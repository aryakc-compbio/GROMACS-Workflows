import numpy as np
import sys

x = []
y = []

filename = sys.argv[1]

with open(filename) as f:
    for line in f:
        if line.startswith(("#", "@")):
            continue

        parts = line.split()

        x.append(float(parts[0]))
        y.append(float(parts[1]))

peak_index = np.argmax(y)

print(f"Peak position: {x[peak_index]} nm")
print(f"Peak height: {y[peak_index]}")
