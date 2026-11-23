number = 5 * 1296**2021 - 4 * 216**2022 + 3 * 36**2023 - 2 * 6**2024 - 2025
count = 0
while number:
    number, digit = divmod(number, 36)
    if digit % 2 == 0:
        count += 1
print(count)
