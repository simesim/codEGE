events = sorted({t for pair in intervals for t in pair})
total = 0
for left, right in zip(events, events[1:]):
    active = sum(a <= left < b for a, b in intervals)
    if active == k:
        total += right - left
print(total)
