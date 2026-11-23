from math import dist
clean = []
for i, p in enumerate(points):
    if any(i != j and dist(p, q) <= radius for j, q in enumerate(points)):
        clean.append(p)
left = [p for p in clean if p[0] < border]
right = [p for p in clean if p[0] >= border]
def center(group):
    return min(group, key=lambda p: sum(dist(p, q) for q in group))
distance = dist(center(left), center(right))
print(len(points) - len(clean), int(distance * 10000))
