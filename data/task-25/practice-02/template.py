def divisors(number):
    found = []
    for d in range(2, int(number**0.5) + 1):
        if number % d == 0:
            found.append(d)
            if number // d != d:
                found.append(number // d)
    return sorted(found)
for number in range(left, right + 1):
    ds = divisors(number)
    if len(ds) >= min_count:
        print(number, min(ds), max(ds))
