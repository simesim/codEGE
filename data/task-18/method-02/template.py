from functools import cache
@cache
def best(i, j, end_i, end_j):
    if (i, j) == (end_i, end_j):
        return grid[i][j]
    tails = []
    if i < end_i:
        tails.append(best(i + 1, j, end_i, end_j))
    if j < end_j:
        tails.append(best(i, j + 1, end_i, end_j))
    return grid[i][j] + max(tails)
before = best(0, 0, r, c)
after = best(r, c, len(grid)-1, len(grid[0])-1)
print(before + after - grid[r][c])
