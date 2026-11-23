from collections import Counter
category = dict(goods)
total = Counter()
for item, count, price in sales:
    total[category[item]] += count * price
winner = min(total, key=lambda name: (-total[name], name))
print(total[target], winner)
