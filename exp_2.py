
import numpy as np
import math
import statistics as st
from scipy import stats

a = np.array([10, 20, 30, 40])
b = np.array([2, 4, 5, 8])

print("Array A:", a)
print("Array B:", b)

print("\nArithmetic Operations:")
print("Addition:", np.add(a, b))
print("Subtraction:", np.subtract(a, b))
print("Multiplication:", np.multiply(a, b))
print("Division:", np.divide(a, b))
print("Exponentiation:", np.power(a, b))
print("Modulus:", np.mod(a, b))

print("\nOther Library Operations:")
print("Mean using Statistics:", st.mean(a.tolist()))
print("Square Root using Math:", math.sqrt(25))
print("Mode using SciPy:", stats.mode(a).mode)
