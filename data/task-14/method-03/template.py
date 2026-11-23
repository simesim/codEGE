start = max(2, max(map(int, digits)) + 1)
for base in range(start, 37):
    if int(digits, base) == value:
        print(base)
