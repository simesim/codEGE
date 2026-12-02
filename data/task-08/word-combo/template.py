from itertools import product
n = int(input())
count = 0
for letters in product('АБВ', repeat=n):
    word = ''.join(letters)
    if word[0] == 'А' and word.count('Б') == 2:
        count += 1
print(count)
