alphabet = 2 ** (b - 1) + 1
first = (u * b + 7) // 8
second = (v * b + 7) // 8
print(alphabet, first + second)
