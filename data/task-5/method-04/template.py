def change(n):
    digits = list(str(n))
    position = n % len(digits)
    digits[position] = str((int(digits[position]) + shift) % 10)
    return int(''.join(digits))
print(change(number))
