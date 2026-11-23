count = 0
for row in rows:
    if sorted(row.count(x) for x in set(row)) == [1] * (len(row) - 2) + [2]:
        count += 1
print(count)
