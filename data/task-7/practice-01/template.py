from math import ceil, log2
bits_per_pixel = max(1, ceil(log2(colors)))
total_bits = width * height * bits_per_pixel
print((total_bits + 7) // 8)
