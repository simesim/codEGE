a = [list(map(int, line.split(';'))) for line in open('18.txt')]
n = len(a)
dp = [[0] * n for _ in range(n)]
for i in range(n):
    for j in range(n):
        if i == 0 and j == 0:
            dp[i][j] = a[i][j]
        else:
            ways = []
            if i > 0:
                ways.append(dp[i - 1][j])
            if j > 0:
                ways.append(dp[i][j - 1])
            dp[i][j] = a[i][j] + max(ways)
print(dp[-1][-1])
