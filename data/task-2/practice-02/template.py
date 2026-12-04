from itertools import permutations, product
names = 'xyz'
found = []
for order in permutations(names):
    ok = True
    for row in rows:
        values = dict(zip(order, row[:3]))
        missing = [key for key, value in values.items() if value is None]
        for choice in product([0, 1], repeat=len(missing)):
            test = dict(values)
            test.update(zip(missing, choice))
            x, y, z = test['x'], test['y'], test['z']
            if ((not x or y) and z) == bool(row[3]):
                break
        else:
            ok = False
            break
    if ok:
        found.append(''.join(order))
print(' '.join(sorted(found)) if found else '-')
