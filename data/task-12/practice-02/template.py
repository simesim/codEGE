def run(length):
    tape = ['1'] * length
    state = 'A'
    for head in range(length):
        if state == 'A':
            tape[head] = '0'
            state = 'B'
        else:
            state = 'A'
    return ''.join(tape)
print(run(n))
print(next(size for size in range(1, 2 * k + 2) if run(size).count('1') == k))
