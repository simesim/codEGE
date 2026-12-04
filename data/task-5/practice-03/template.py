def result(n):
    bits = bin(n)[2:]
    extra = str(bits.count('1') % 2)
    return int(bits + extra, 2)
values = [result(n) for n in range(left, right + 1)]
print(max(values))
