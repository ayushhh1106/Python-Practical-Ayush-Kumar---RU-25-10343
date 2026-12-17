# Name: <YourName> | Roll No: <RollNo> | Unit: 4 | Question: 4.3
import numpy as np

rng = np.random.default_rng(42)
arr = rng.integers(100, 1000, 120).astype(float)   # 1D, 120 values
arr[[5, 50, 77]] = -1                               # invalid readings
m = arr.reshape(30, 4)                              # (30 days, 4 stores)

median_valid = np.median(m[m >= 0])
m = np.where(m < 0, median_valid, m)                # replace invalid with median
weekly = m.reshape(3, 10, 4)                        # 3 blocks of 10 days

print("Shape:", m.shape, "| Weekly view:", weekly.shape)
print("Row sums (first 5 days):", m.sum(axis=1)[:5])
print("Column mean:", m.mean(axis=0).round(2))
print("Column std :", m.std(axis=0).round(2))
print("Best day per store (argmax):", m.argmax(axis=0))
print("Block 2, store 3 slice:", weekly[1, :, 2])
print("First 5 days, stores 1-2:\n", m[:5, :2])

p90 = np.percentile(m, 90)
print(f"90th percentile = {p90:.1f}; outliers:", m[m > p90])

share = m / m.sum(axis=1, keepdims=True) * 100       # broadcasting
print("Store share % on day 1:", share[0].round(2))
with_tax = m * 1.18
print("With 18% tax, day 1:", with_tax[0].round(2))
