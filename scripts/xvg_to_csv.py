import pandas as pd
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

df = pd.DataFrame({
    "X": x,
    "Y": y
})

df.to_csv("output.csv", index=False)

print("CSV file saved as output.csv")
