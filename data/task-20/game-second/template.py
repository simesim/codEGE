N = int(input())
def moves(s):
    return (s + 1, s * 2)
def win1(s):
    return any(x >= N for x in moves(s))
count = 0
for s in range(1, N):
    if win1(s):
        continue
    if any(t < N and all(u < N and win1(u) for u in moves(t))
           for t in moves(s)):
        count += 1
print(count)
