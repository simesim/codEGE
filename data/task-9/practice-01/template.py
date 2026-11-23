count = 0
for row in rows:
    if 2 * max(row) < sum(row):
        count += 1
print(count)
