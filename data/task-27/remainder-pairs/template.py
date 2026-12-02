seen = [0, 0, 0]
answer = 0
for line in open('27.txt'):
    x = int(line)
    r = x % 3
    answer += seen[(-r) % 3]
    seen[r] += 1
print(answer)
