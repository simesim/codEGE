maximum = 0
for x in range(n + 1):
    for y in range(n - x + 1):
        maximum = max(maximum, x + 2 * y)
print(maximum)
