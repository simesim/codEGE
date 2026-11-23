total = 0
for district, amount in rows:
    if district == target:
        total += amount
print(total)
