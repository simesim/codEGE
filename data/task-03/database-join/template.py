prices = {}
for line in open('prices.txt'):
    product, price = map(int, line.split())
    prices[product] = price
total = 0
for line in open('purchases.txt'):
    product, quantity = map(int, line.split())
    total += prices[product] * quantity
print(total)
