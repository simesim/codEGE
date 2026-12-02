from functools import lru_cache
processes = {}
for line in open('22.txt'):
    name, duration, deps = line.split()
    processes[name] = (int(duration), [] if deps == '0' else deps.split(','))
@lru_cache(None)
def finish(name):
    duration, deps = processes[name]
    return duration + max((finish(x) for x in deps), default=0)
print(max(finish(name) for name in processes))
