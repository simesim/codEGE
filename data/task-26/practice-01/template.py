sizes = sorted(sizes)
used = 0
count = 0
for size in sizes:
    if used + size > capacity:
        break
    used += size
    count += 1
limit = capacity - used + sizes[count - 1]
print(count, max(size for size in sizes if size <= limit))
