values = [1]
while len(values) <= k or values[-1] <= limit:
    values.append(2 * values[-1] + 1)
first = next(i for i, value in enumerate(values) if value > limit)
print(values[k], first)
