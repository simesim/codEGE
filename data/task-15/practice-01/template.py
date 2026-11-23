for a in range(256):
    if all((x & mask) == 0 or (x & a) != 0 for x in range(256)):
        print(a)
        break
