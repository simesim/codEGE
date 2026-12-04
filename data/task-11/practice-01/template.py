from math import ceil, log2
symbol_bits = max(1, ceil(log2(alphabet)))
name_bytes = (name_length * symbol_bits + 7) // 8
age_bytes = (age_bits + 7) // 8
identifier_bytes = (identifier_bits + 7) // 8
print((name_bytes + age_bytes + identifier_bytes) * records)
