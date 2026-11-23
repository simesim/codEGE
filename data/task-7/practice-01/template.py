depth = (colors - 1).bit_length()
bits = w * h * depth
print((bits + 7) // 8)
