from functools import lru_cache
graph = {}
for line in open('graph.txt'):
    a, b = map(int, line.split())
    graph.setdefault(a, []).append(b)
@lru_cache(None)
def ways(v):
    if v == 5:
        return 1
    return sum(ways(to) for to in graph.get(v, []))
print(ways(1))
