import re
number = r'(?:0|[1-9][0-9]*)'
pattern = rf'(?=({number}(?:[+]{number})*))'
best = max((len(m[1]) for m in re.finditer(pattern, text)), default=0)
print(best)
