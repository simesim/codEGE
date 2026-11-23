distance = [float('inf')] * n
distance[0] = 0
for a, b, weight in sorted(edges):
    distance[b] = min(distance[b], distance[a] + weight)
print(distance[-1])
