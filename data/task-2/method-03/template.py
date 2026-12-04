from itertools import permutations
names = 'xyz'
answers = []
for order in permutations(names):
    valid = True
    for row in rows:
        data = dict(zip(order, row[:3]))
        x, y, z = data['x'], data['y'], data['z']
        if int((not x or y) and z) != row[3]:
            valid = False
    if valid:
        answers.append(''.join(order))
print(' '.join(sorted(answers)) if answers else '-')
