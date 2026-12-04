import re
pattern = r'[0-9]+(?:[+\-][0-9]+)*'
found = re.findall(pattern, text)
print(max((len(part) for part in found), default=0))
