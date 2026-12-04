from itertools import permutations
words = set(permutations(letters))
answer = sum(1 for word in words if word[0] != banned and word[-1] == last)
print(answer)
