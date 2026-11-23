first = {(x, y) for x in range(n + 1) for y in range(n + 1)}
second = {(x + shift, y) for x, y in first}
print(len(first & second), len(first | second))
