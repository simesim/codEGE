T = int(input())
answers = []
for n in range(1, 1000):
    s = bin(n)[2:]
    if n % 2 == 0:
        s += '00'
    else:
        s += '11'
    r = int(s, 2)
    if r > T:
        answers.append(r)
print(min(answers))
