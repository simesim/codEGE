from math import ceil
bits = frequency * seconds * bits_per_sample * channels
bytes_total = ceil(bits / 8)
transmit = ceil(bits / channel_bps)
print(bytes_total, transmit)
