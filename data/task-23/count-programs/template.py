def paths(value):
    if value == 11 or value > 20:
        return 0
    if value == 20:
        return 1
    return paths(value + 1) + paths(value * 2) + paths(value ** 2)
print(paths(2))
