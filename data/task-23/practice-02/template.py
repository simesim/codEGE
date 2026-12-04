from functools import cache
@cache
def paths(a, b):
    if a == b:
        return 1
    if a > b or a in forbidden:
        return 0
    return paths(a + 1, b) + paths(a * 2, b)
print(paths(start, required) * paths(required, finish) if required not in forbidden else 0)
