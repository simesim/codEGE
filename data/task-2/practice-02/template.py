from itertools import permutations, product
for order in permutations('xyz'):
    options = []
    for row in rows:
        matches = []
        for bits in product(range(2), repeat=3):
            v = dict(zip(order, bits))
            result = v['x'] and (not v['y'] or v['z'])
            if result == row[-1] and all(a in (-1, b) for a, b in zip(row, bits)):
                matches.append(bits)
        options.append(matches)
    if any(len(set(choice)) == len(rows) for choice in product(*options)):
        print(''.join(order))
