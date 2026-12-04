def moves(a, b):
    return [(a+1,b),(a,b+1),(a*2,b),(a,b*2)]
def won(a, b):
    return a + b >= target
answer = []
for second in range(1, max_second + 1):
    starts = moves(first, second)
    bad = [position for position in starts if not won(*position)]
    if bad and all(any(won(*nxt) for nxt in moves(*pos)) for pos in bad):
        answer.append(second)
print(*answer)
