current = best = 0
for t in range(min(a for a,b in intervals), max(b for a,b in intervals)):
    active = sum(a <= t < b for a,b in intervals)
    if active == k:
        current += 1
        best = max(best, current)
    else:
        current = 0
print(best)
