from math import isqrt
for n in range(low, high + 1):
    divisors = set()
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            divisors.update((d, n // d))
    if len(divisors) == 2:
        print(n, max(divisors))
