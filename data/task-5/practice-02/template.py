def result(n):
    bits = bin(n)[2:]
    parity = str(bits.count('1') % 2)
    return int(bits + parity, 2)
answer = -1
for n in range(1, maximum + 1):
    if result(n) > threshold:
        answer = n
        break
print(answer)
