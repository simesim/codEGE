with open('26.txt') as f:
    n = int(f.readline())
    intervals = [tuple(map(int, f.readline().split())) for _ in range(n)]
intervals.sort(key=lambda pair: pair[1])
finish = -1
count = 0
for start, end in intervals:
    if start >= finish:
        count += 1
        finish = end
print(count)
