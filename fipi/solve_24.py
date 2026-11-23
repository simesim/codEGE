from pathlib import Path

text = Path(__file__).with_name('1_24.txt').read_text().strip()
left = count = best = 0
for right in range(len(text)):
    if right > left and text[right - 1:right + 1] == 'BC':
        count += 1
    while count > 190:
        if text[left:left + 2] == 'BC':
            count -= 1
        left += 1
    if count == 190:
        best = max(best, right - left + 1)
print(best)
