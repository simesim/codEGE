from functools import lru_cache
@lru_cache(None)
def f(n):
    if n == 1:
        return 2
    return f(n - 1) + 3 * n
n = int(input())
print(f(n))
