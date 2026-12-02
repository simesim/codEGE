from itertools import product
k = int(input())
count = 0
for x, y, z in product((0, 1), repeat=3):
    F = (x and y) or z
    if F and x + y + z >= k:
        count += 1
print(count)
