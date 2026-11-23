for x in range(2030, 0, -1):
    number = 3 ** 100 - x
    zeros = 0
    while number > 0:
        number, digit = divmod(number, 3)
        if digit == 0:
            zeros += 1
    if zeros == 1:
        print(x)
        break
