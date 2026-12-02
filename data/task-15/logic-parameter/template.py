M = int(input())
answers = []
for A in range(1, M + 1):
    ok = True
    for x in range(1, M + 1):
        if not (x % A == 0 or x % 6 != 0):
            ok = False
            break
    if ok:
        answers.append(A)
print(max(answers))
