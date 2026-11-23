from collections import Counter
total = sum(price for item, price, status in rows)
sold, stock = Counter(), Counter()
prices = {}
for item, price, status in rows:
    if price * len(rows) > total:
        prices[item] = price
        if status == 0:
            sold[item] += 1
        else:
            stock[item] += 1
leader = max(prices, key=lambda i: (sold[i], prices[i], -stock[i]))
print(prices[leader] * sold[leader], stock[leader])
