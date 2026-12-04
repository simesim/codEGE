from collections import Counter
answer = 0
for row in rows:
    frequencies = Counter(row)
    if max(frequencies.values()) == repeats and len(frequencies) == unique_count:
        answer += 1
print(answer)
