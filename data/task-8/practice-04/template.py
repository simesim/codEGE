from itertools import product, permutations
count = 0
for index, word in enumerate(product(alphabet, repeat=n), 1):
    if word.count(alphabet[0]) == 1:
        count = index
print(count)
