def inside(rect, x, y):
    a, b, c, d = rect
    return a < x < c and b < y < d
count = 0
for x in range(xmin, xmax + 1):
    for y in range(ymin, ymax + 1):
        if inside(first, x, y) and not inside(second, x, y):
            count += 1
print(count)
