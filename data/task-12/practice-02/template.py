def run(tape):
    cells = {i: value for i, value in enumerate(tape)}
    head = 0
    state = 'q0'
    for _ in range(max_steps):
        if state == 'stop':
            break
        symbol = cells.get(head, '_')
        key = state + ':' + symbol
        if key not in rules:
            break
        write, shift, state = rules[key]
        cells[head] = write
        head += shift
    return ''.join(cells.get(i, '_') for i in range(len(tape)))
for amount in range(1, max_ones + 1):
    tape = '1' * amount + '_'
    if run(tape).count('1') == target_ones:
        print(amount)
        break
else:
    print(-1)
