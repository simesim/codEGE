from statistics import median
particles = []
for line in open('27.txt'):
    m, vx, vy = map(float, line.split())
    energy = m * (vx ** 2 + vy ** 2) / 2
    particles.append(energy)
particles.sort()
groups = [[particles[0]]]
for energy in particles[1:]:
    if energy - groups[-1][-1] > 2:
        groups.append([energy])
    else:
        groups[-1].append(energy)
centers = [median(group) for group in groups]
print(len(groups), int(max(centers)))
