a = [int(x) for x in open('17.txt')]
sums = []
for i in range(len(a) - 1):
    x, y = a[i], a[i + 1]
    if x % 2 != 0 and y % 2 != 0:
        sums.append(x + y)
print(len(sums), max(sums) if sums else 0)
