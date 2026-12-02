count = 0
for line in open('9.txt'):
    a = list(map(int, line.strip().split(';')))
    if len(set(a)) == 2:
        count += 1
print(count)
