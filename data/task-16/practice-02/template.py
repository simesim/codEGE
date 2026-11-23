f, g = 1, 2
for i in range(1, n + 1):
    f, g = g + i, 2 * f
print(f, g)
