from itertools import product
count = 0
for digits in product(range(base), repeat=length):
    if digits[0] == 0 or digits.count(special_digit) != required:
        continue
    if sum(digits) % divisor == 0:
        count += 1
print(count)
