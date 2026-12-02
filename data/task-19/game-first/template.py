N = int(input())
answers = []
for s in range(1, N):
    if s + 3 >= N or s * 2 >= N:
        answers.append(s)
print(len(answers))
