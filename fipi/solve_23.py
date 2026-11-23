from functools import cache

@cache
def ways(x):
    if x == 14 or x > 39:
        return 0
    if x == 39:
        return 1
    return ways(x + 1) + ways(2 * x) + ways(3 * x)

print(ways(2))
