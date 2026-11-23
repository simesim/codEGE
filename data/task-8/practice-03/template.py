from itertools import product, permutations
count = 0
for index, word in enumerate(product(alphabet, repeat=n), 1):
    if word[0] != '0' and len(set(word)) == n:
        count += 1
print(count)
