def inside(rect, x, y):
    a, b, c, d = rect
    return a < x < c and b < y < d
left = right = both = 0
for x in range(xmin, xmax + 1):
    for y in range(ymin, ymax + 1):
        one = inside(rect_a, x, y)
        two = inside(rect_b, x, y)
        left += one
        right += two
        both += one and two
print(both, left + right - both)
