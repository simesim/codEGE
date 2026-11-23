total = sum(values)
size = len(values)
sums = []
for i in range(size - k + 1):
    block = values[i:i+k]
    if sum(x * size > total for x in block) == 1:
        sums.append(sum(block))
print(len(sums), max(sums))
