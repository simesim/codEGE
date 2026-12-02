n, base = map(int, input().split())
count = 0
if n == 0:
    count = 1
while n > 0:
    if n % base == 0:
        count += 1
    n //= base
print(count)
