from pathlib import Path
from collections import Counter

file = Path(__file__).with_name('1_26.txt')
with file.open() as data:
    n = int(next(data))
    rows = [tuple(map(int, line.split())) for line in data if line.strip()]

total = sum(price for item, price, status in rows)
sold, stock = Counter(), Counter()
prices = {}
for item, price, status in rows:
    if price * n > total:
        prices[item] = price
        if status == 0:
            sold[item] += 1
        else:
            stock[item] += 1
leader = max(prices, key=lambda item: (sold[item], prices[item], -stock[item]))
print(sold[leader] * prices[leader], stock[leader])
