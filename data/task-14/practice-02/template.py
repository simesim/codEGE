for x in '0123456789ABCDEF':
    value = int('A' + x + 'B', 16)
    if value % divisor == 0:
        print(value // divisor)
        break
