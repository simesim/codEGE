def schedule(tasks):
    finished = {}
    periods = []
    for key, duration, deps in tasks:
        start = max((finished[dep] for dep in deps), default=0)
        end = start + duration
        finished[key] = end
        periods.append((start, end))
    return periods
periods = schedule(processes)
points = sorted({point for pair in periods for point in pair})
result = 0
for left, right in zip(points, points[1:]):
    active = sum(start <= left < end for start, end in periods)
    if active == exact:
        result += right - left
print(result)
