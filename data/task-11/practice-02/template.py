from math import ceil, log2
bits = max(1, ceil(log2(alphabet)))
answer = -1
for length in range(1, maximum_length + 1):
    if (length * bits + 7) // 8 == record_bytes:
        answer = length
        break
print(answer)
