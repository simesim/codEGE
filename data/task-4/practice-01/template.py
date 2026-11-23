from itertools import product
length = 1
answer = ''
while not answer:
    for bits in product('01', repeat=length):
        word = ''.join(bits)
        if all(not word.startswith(c) and not c.startswith(word) for c in codes):
            answer = word
            break
    length += 1
print(answer)
