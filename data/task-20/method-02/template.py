def win(a, b, turns):
    if a + b >= goal:
        return turns % 2 == 0
    if turns == 0:
        return False
    moves = [(a+4, b), (a, b+4), (3*a, b), (a, 3*b)]
    results = [win(x, y, turns-1) for x, y in moves]
    return any(results) if turns % 2 else all(results)
starts = [s for s in range(1, goal-11) if win(11, s, 3) and not win(11, s, 1)]
print(*starts[:2])
