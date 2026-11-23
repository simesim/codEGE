def transform(n):
    bits = bin(n)[2:]
    parity = str(bits.count('1') % 2)
    return int(bits + parity, 2)
print(transform(limit))
