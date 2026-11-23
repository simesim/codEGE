selected = [x for x in values if x < 0 and abs(x) % 10 == 7]
print(len(selected), min(selected))
