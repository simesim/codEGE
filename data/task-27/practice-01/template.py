from math import dist
groups = [[p for p in points if p[0] < border],
          [p for p in points if p[0] >= border]]
for group in groups:
    center = min(group, key=lambda p: (sum(dist(p, q) for q in group), p))
    print(*center)
