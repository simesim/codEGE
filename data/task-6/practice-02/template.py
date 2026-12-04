area2 = 0
perimeter = 0
for i in range(len(points)):
    x1, y1 = points[i]
    x2, y2 = points[(i + 1) % len(points)]
    area2 += x1 * y2 - x2 * y1
    perimeter += abs(x2 - x1) + abs(y2 - y1)
print(abs(area2) // 2, perimeter)
