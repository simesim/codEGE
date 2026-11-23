from itertools import product
for x, y, z in product(range(2), repeat=3):
    value = (not x or y) and z
    if value == goal:
        print(x, y, z)
