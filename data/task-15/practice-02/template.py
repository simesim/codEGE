def inside(x, segment):
    return segment[0] <= x <= segment[1]
answer = []
for a in range(limit + 1):
    A = [a, a + width]
    valid = True
    for x in range(limit + width + 1):
        if inside(x, P) and not inside(x, Q) and not inside(x, A):
            valid = False
    if valid:
        answer.append(a)
print(min(answer) if answer else -1)
