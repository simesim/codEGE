def value_with_digit(x):
    value = 0
    for symbol in representation.replace('x', str(x)):
        value = value * base + int(symbol)
    return value
answer = [x for x in range(min(base, 10)) if value_with_digit(x) % divisor == 0]
print(*answer)
