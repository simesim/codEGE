from itertools import product
valid = []
for letters in product(sorted(alphabet), repeat=length):
    word = ''.join(letters)
    if word[position] == required_letter and word.count(required_letter) == count:
        valid.append(word)
print(valid[0], valid[-1]) if valid else print('-')
