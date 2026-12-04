total = 0
for row in records:
    if row['category'] == needed and row['price'] >= minimum:
        total += row['price'] * row['count']
print(total)
