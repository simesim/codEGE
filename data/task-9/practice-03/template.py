count = 0
for row in rows:
    if sum(x for x in row if row.count(x) > 1) > sum(x for x in row if row.count(x) == 1):
        count += 1
print(count)
