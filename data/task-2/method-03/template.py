from itertools import permutations
for order in permutations('xyz'):
    for a, b, c, result in rows:
        values = dict(zip(order, (a, b, c)))
        if (values['x'] and (values['y'] or not values['z'])) != result:
            break
    else:
        print(''.join(order))
