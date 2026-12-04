from math import ceil, log2
bits = max(1, ceil(log2(alphabet)))
bytes_one = (length * bits + 7) // 8 + extra_bytes
print(total_bytes // bytes_one)
