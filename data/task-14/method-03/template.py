answer = []
for base in range(low, high + 1):
    if all(int(symbol) < base for symbol in digits):
        number = 0
        for symbol in digits:
            number = number * base + int(symbol)
        if number == target:
            answer.append(base)
print(*answer)
