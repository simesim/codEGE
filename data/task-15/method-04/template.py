answer = []
for A in range(a_min, a_max + 1):
    valid = True
    for x in range(limit + 1):
        for y in range(limit + 1):
            if x + y > A and x < x_bound and y < y_bound:
                valid = False
    if valid:
        answer.append(A)
print(min(answer) if answer else -1)
