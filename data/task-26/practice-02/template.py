end = -1
count = 0
for start, finish in sorted(events, key=lambda e: e[1]):
    if start >= end:
        end = finish
        count += 1
print(count)
