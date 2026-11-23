def edit(n):
    text = '1' * n
    while '111' in text:
        text = text.replace('111', '2', 1)
    return text
print(edit(limit))
print(next(n for n in range(1, limit + 1) if edit(n).count('2') == k))
