from functools import cache
@cache
def F(n):
    if n <= 1:
        return 1
    return F(n - 1) + 2 * F(n - 2)
answer = -1
for n in range(1, maximum + 1):
    if F(n) == target:
        answer = n
        break
print(answer)
