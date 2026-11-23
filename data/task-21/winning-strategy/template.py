def win(stones, moves):
    if stones >= 38:
        return moves % 2 == 0
    if moves == 0:
        return False
    outcomes = [win(s, moves - 1) for s in (stones + 1, stones * 2)]
    return any(outcomes) if moves % 2 else all(outcomes)
starts = [s for s in range(1, 38) if win(s, 4) and not win(s, 2)]
print(min(starts))
