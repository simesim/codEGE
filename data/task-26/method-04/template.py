products.sort(key=lambda item: (-item[1], item[0]))
selected = products[:limit]
print(sum(price for name, price in selected), selected[-1][0] if selected else '-')
