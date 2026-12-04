count = 0
for row in rows:
    ordered = sorted(row)
    small = sum(ordered[:group_size])
    large = sum(ordered[-group_size:])
    if large > factor * small:
        count += 1
print(count)
