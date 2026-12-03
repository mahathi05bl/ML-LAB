
from scipy.spatial import distance

a = (1, 1)
b = (4, 5)

d = distance.euclidean(a, b)

print("Point A:", a)
print("Point B:", b)
print("Euclidean Distance:", d)
