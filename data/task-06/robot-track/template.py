n = int(input())
steps = list(map(int, input().split()))
x = y = 0
direction = 0
for step in steps[:n]:
    if direction == 0:
        x += step
    elif direction == 1:
        y -= step
    elif direction == 2:
        x -= step
    else:
        y += step
    direction = (direction + 1) % 4
print(x, y)
