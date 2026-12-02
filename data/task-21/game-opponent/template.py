N = int(input())
def moves(s):
    return (s + 1, s * 2)
def can_finish(s):
    return any(t >= N for t in moves(s))
answers = []
for s in range(1, N):
    if can_finish(s):
        continue
    if all(t < N and can_finish(t) for t in moves(s)):
        answers.append(s)
print(len(answers))
