def transform(n):
    bits = bin(n)[2:]
    parity = str(bits.count('1') % 2)
    return int(bits + parity, 2)
print(next(n for n in range(1, limit + 1) if transform(n) > limit))
