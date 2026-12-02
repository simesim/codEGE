from functools import lru_cache
A, B = map(int, input().split())
@lru_cache(None)
def ways(x):
    if x == B:
        return 1
    if x > B:
        return 0
    return ways(x + 1) + ways(x * 2)
print(ways(A))
