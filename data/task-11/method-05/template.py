from math import ceil, log2
answer = -1
for alphabet in range(1, upper_bound + 1):
    bits = max(1, ceil(log2(alphabet)))
    code_bytes = (length * bits + 7) // 8
    flag_bytes = (flag_bits + 7) // 8
    if records * (code_bytes + flag_bytes) >= minimum_bytes:
        answer = alphabet
        break
print(answer)
