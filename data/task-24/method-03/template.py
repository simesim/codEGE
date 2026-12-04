first_start = -1
answer = 0
for i, char in enumerate(text):
    if char == start_symbol and first_start < 0:
        first_start = i
    if char == finish_symbol and first_start >= 0:
        answer = max(answer, i - first_start + 1)
print(answer)
