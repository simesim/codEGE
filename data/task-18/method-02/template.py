def best_to(target):
    n = len(grid)
    m = len(grid[0])
    dp = [[-1] * m for _ in range(n)]
    dp[0][0] = grid[0][0]
    for i in range(n):
        for j in range(m):
            if i == 0 and j == 0:
                continue
            options = []
            if i > 0 and dp[i-1][j] >= 0:
                options.append(dp[i-1][j])
            if j > 0 and dp[i][j-1] >= 0:
                options.append(dp[i][j-1])
            if options:
                dp[i][j] = max(options) + grid[i][j]
    return dp[target[0]][target[1]]
start = best_to(checkpoint)
part = [row[checkpoint[1]:] for row in grid[checkpoint[0]:]]
grid = part
finish = best_to([len(part)-1, len(part[0])-1])
print(start + finish - part[0][0])
