import matplotlib.pyplot as plt
import sys
import os

file1 = sys.argv[1]
file2 = sys.argv[2]

x1 = []
y1 = []

x2 = []
y2 = []

with open(file1) as f:
    for line in f:
        if line.startswith(("#", "@")):
            continue

        parts = line.split()

        x1.append(float(parts[0]))
        y1.append(float(parts[1]))

with open(file2) as f:
    for line in f:
        if line.startswith(("#", "@")):
            continue

        parts = line.split()

        x2.append(float(parts[0]))
        y2.append(float(parts[1]))

label1 = os.path.basename(file1)
label2 = os.path.basename(file2)

plt.plot(x1, y1, label=label1)
plt.plot(x2, y2, label=label2)

plt.xlabel("Distance (nm)")
plt.ylabel("g(r)")
plt.title("RDF Comparison")

plt.legend()

plt.savefig("rdf_comparison.png", dpi=300)

print("Comparison plot saved as rdf_comparison.png")
