selected = []
for value in numbers:
    if value % divisor == remainder and value > threshold:
        selected.append(value)
print(len(selected), min(selected) if selected else 0)
