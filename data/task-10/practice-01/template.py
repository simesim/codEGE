import re
flags = re.IGNORECASE if ignore_case else 0
pattern = r'(?<!\w)' + re.escape(word) + r'(?!\w)'
answer = len(re.findall(pattern, text, flags))
print(answer)
