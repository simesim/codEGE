rest = n
factors = []
d = 2
while d * d <= rest:
    while rest % d == 0:
        factors.append(d)
        rest //= d
    d += 1
if rest > 1:
    factors.append(rest)
print(*factors)
print(sum(map(int, str(n))))
