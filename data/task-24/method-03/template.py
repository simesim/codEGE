best = 0
for block in text.split('X'):
    left = block.find('A')
    right = block.rfind('B')
    if 0 <= left < right:
        best = max(best, right - left + 1)
print(best)
