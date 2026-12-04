def moves(a, b):
    return [(a+1,b),(a,b+1),(a*2,b),(a,b*2)]
def win(a, b):
    return a + b >= target
def win_in_one(position):
    return any(win(*next_position) for next_position in moves(*position))
def can_force_second(a, b):
    for state in moves(a, b):
        if win(*state):
            continue
        answers = moves(*state)
        if all(not win(*reply) and win_in_one(reply) for reply in answers):
            return True
    return False
found = [b for b in range(1, limit + 1) if can_force_second(first, b)]
print(*found[:2])
