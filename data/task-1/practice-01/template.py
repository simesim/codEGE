from itertools import permutations
target = {tuple(sorted(edge)) for edge in edges}
for order in permutations('ABCD'):
    mapped = {tuple(sorted((order[a], order[b]))) for a, b in roads}
    if mapped == target:
        print(''.join(order))
