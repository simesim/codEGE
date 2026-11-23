from functools import cache
@cache
def sums(row, col):
    coin = grid[row][col]
    tails = []
    if col + 1 < len(grid[row]) and [row, col] not in right_wall:
        tails.append(sums(row, col + 1))
    if row + 1 < len(grid) and [row, col] not in down_wall:
        tails.append(sums(row + 1, col))
    if not tails:
        return coin, coin
    return coin + max(high for high, low in tails), coin + min(low for high, low in tails)
print(*sums(0, 0))
