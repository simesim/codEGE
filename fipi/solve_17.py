from pathlib import Path

file = Path(__file__).with_name('1_17.txt')
values = list(map(int, file.read_text().split()))
limit = min(x for x in values if x > 0 and x % 123 == 0)
sums = [a + b for a, b in zip(values, values[1:]) if a + b < limit]
print(len(sums), abs(max(sums)))
