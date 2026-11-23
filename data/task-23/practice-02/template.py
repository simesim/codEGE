def paths(a, b):
    counts = {a: 1}
    for x in range(a, b):
        for y in (x + 1, 2 * x):
            counts[y] = counts.get(y, 0) + counts.get(x, 0)
    return counts.get(b, 0)
print(paths(start, via) * paths(via, finish))
