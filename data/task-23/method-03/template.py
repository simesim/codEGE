from heapq import heappop, heappush
queue = [(0, start)]
distance = {start: 0}
while queue:
    cost, vertex = heappop(queue)
    if cost != distance[vertex]:
        continue
    for end, weight in graph.get(vertex, []):
        new = cost + weight
        if new < distance.get(end, float('inf')):
            distance[end] = new
            heappush(queue, (new, end))
print(distance.get(finish, -1))
