count = 0
for column in zip(*rows):
    total = sum(column)
    for row, value in zip(rows, column):
        if value * len(column) > total and row.count(value) == 1:
            count += 1
print(count)
