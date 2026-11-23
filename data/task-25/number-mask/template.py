from fnmatch import fnmatchcase
for number in range(2024, 10 ** 10 + 1, 2024):
    if fnmatchcase(str(number), '1?2157*4'):
        print(number, number // 2024)
