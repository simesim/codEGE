from functools import cache
@cache
def guaranteed(a, b, step):
    if a + b >= target:
        return step in (2, 4)
    if step == 4:
        return False
    positions = [(a+1,b),(a,b+1),(a*2,b),(a,b*2)]
    checks = [guaranteed(x,y,step+1) for x,y in positions]
    return all(checks) if step % 2 == 0 else any(checks)
answers = [b for b in range(1, limit + 1) if guaranteed(first,b,0)]
print(*answers[:2])
