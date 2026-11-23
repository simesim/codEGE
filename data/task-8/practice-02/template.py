from itertools import product, permutations
count = 0
for index, word in enumerate(permutations(alphabet, n), 1):
    if word[0] != alphabet[0]:
        count += 1
print(count)
