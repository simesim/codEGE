import re
words = re.findall(r'\w+', text.casefold())
print(words.count(word.casefold()))
