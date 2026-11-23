digits = str(n)
remainder = sum(map(int, digits)) % 3
print(int(str(remainder) + digits[1:]))
