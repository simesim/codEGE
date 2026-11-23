bits = (alphabet - 1).bit_length()
size = (bits * length + 7) // 8
print(count * (size + extra))
