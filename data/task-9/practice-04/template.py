column_sums = [sum(row[j] for row in rows) for j in range(len(rows[0]))]
answer = 0
for row in rows:
    if sum(row) > limit:
        for j, value in enumerate(row):
            if value > column_sums[j] / len(rows):
                answer += 1
print(answer)
