from functools import cache
@cache
def F(n):
    if n <= 1:
        return 1
    return F(n - 1) + G(n - 2)
@cache
def G(n):
    if n <= 1:
        return 2
    return G(n - 1) + F(n - 2)
print(F(n), G(n))
