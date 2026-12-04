from itertools import permutations
names = sorted(graph)
answer = []
for order in permutations(range(len(names))):
    place = dict(zip(names, order))
    correct = True
    for a in names:
        for b in names:
            edge = b in graph[a]
            listed = distances[place[a]][place[b]] > 0
            if edge != listed:
                correct = False
    if correct:
        answer.append(distances[place[start]][place[finish]])
print(min(answer) if answer else -1)
