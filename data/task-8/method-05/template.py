from itertools import product
numbers = []
for index, word in enumerate(product(alphabet, repeat=n), 1):
    if word[0] == start and word[-1] == end:
        numbers.append(index)
print(numbers[0], numbers[-1])
