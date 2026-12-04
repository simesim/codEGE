from itertools import product
words = [''.join(word) for word in product(sorted(alphabet), repeat=length)]
print(words.index(target) + 1 if target in words else -1)
