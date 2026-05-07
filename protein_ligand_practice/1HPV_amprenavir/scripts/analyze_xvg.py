import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import sys
import os

x = []
y = []

filename = sys.argv[1]

with open(filename) as f:
    for line in f:
        if line.startswith(("#", "@")):
            continue

        parts = line.split()

        if len(parts) >= 2:
            x.append(float(parts[0]))
            y.append(float(parts[1]))

basename = os.path.basename(filename).lower()

if "rmsd" in basename:
    xlabel = "Time (ps)"
    ylabel = "RMSD (nm)"
    title = "RMSD vs Time"

elif "rdf" in basename:
    xlabel = "Distance (nm)"
    ylabel = "g(r)"
    title = "Radial Distribution Function"

elif "msd" in basename:
    xlabel = "Time (ps)"
    ylabel = "MSD"
    title = "Mean Square Displacement"

elif "sasa" in basename:
    xlabel = "Time (ps)"
    ylabel = "SASA"
    title = "SASA Analysis"

else:
    xlabel = "X"
    ylabel = "Y"
    title = "XVG Analysis"

average = np.mean(y)

print(f"Average: {average}")

df = pd.DataFrame({
    xlabel: x,
    ylabel: y
})

df.to_csv("output.csv", index=False)

plt.plot(x, y)

plt.xlabel(xlabel)
plt.ylabel(ylabel)
plt.title(title)

plt.savefig("plot.png", dpi=300)

print("Plot saved as plot.png")
print("CSV saved as output.csv")
