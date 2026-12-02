L, R = map(int, input().split())
answer = 0
for n in range(L, R + 1):
    count = 0
    for d in range(1, n + 1):
        if n % d == 0:
            count += 1
    if count == 4:
        answer += 1
print(answer)
