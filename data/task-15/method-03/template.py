answer = []
for a in range(1, a_max + 1):
    valid = True
    for x in range(1, x_max + 1):
        if x % a == 0 and x % divisor != 0:
            valid = False
    if valid:
        answer.append(a)
print(max(answer) if answer else -1)
