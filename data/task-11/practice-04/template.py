from math import ceil, log2
best = 0
for alphabet in range(1, upper_bound + 1):
    bits = max(1, ceil(log2(alphabet)))
    bytes_one = (length * bits + 7) // 8
    if bytes_one * records <= memory_bytes:
        best = alphabet
print(best)
