from itertools import product
result = '-'
for size in range(1, max_bits + 1):
    for bits in product('01', repeat=size):
        word = ''.join(bits)
        if all(not word.startswith(other) and not other.startswith(word) for other in existing):
            result = word
            break
    if result != '-':
        break
print(result)
