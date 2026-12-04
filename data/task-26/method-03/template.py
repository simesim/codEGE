cells = [0] * capacity_count
successful = 0
for start, duration in requests:
    free = [i for i in range(len(cells)) if cells[i] <= start]
    if free:
        slot = free[0]
        cells[slot] = start + duration
        successful += 1
print(successful, max(cells) if cells else 0)
