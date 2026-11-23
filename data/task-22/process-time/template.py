from functools import cache
processes = {}
with open('22.txt') as file:
    for line in file:
        number, duration, *parents = map(int, line.split())
        processes[number] = duration, parents
@cache
def finish(number):
    duration, parents = processes[number]
    start = max((finish(p) for p in parents if p != 0), default=0)
    return start + duration
print(max(finish(number) for number in processes))
