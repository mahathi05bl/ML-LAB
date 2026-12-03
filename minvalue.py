
import numpy as np
from scipy.optimize import minimize

def f(x):
    return (x - 3)**2

x_values = np.arange(0, 6.5, 0.5)

print("X\tY")
print("----------------")

for x in x_values:
    print(f"{x:.1f}\t{f(x):.2f}")

result = minimize(lambda x: f(x[0]), x0=[0])

print("\nMinimum X value:", round(result.x[0], 2))
print("Minimum Y value:", round(result.fun, 2))
