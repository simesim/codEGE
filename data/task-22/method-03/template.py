finished = {}
intervals = []
for key, duration, deps in processes:
    begin = max((finished[x] for x in deps), default=0)
    end = begin + duration
    finished[key] = end
    intervals.append((begin, end))
intervals.sort()
longest = 0
start = end = 0
for left, right in intervals:
    if left > end:
        longest = max(longest, end - start)
        start, end = left, right
    else:
        end = max(end, right)
print(max(longest, end - start))
