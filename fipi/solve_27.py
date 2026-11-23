from itertools import combinations
from math import dist
from pathlib import Path


def read_groups(filename, count):
    groups = [[] for _ in range(count)]
    for line in Path(__file__).with_name(filename).read_text().splitlines():
        x, y, star = line.replace(',', '.').split()
        point = float(x), float(y)
        # Разделяющие прямые выбраны по разрывам координат этих двух файлов.
        if count == 2:
            index = int(point[1] > 14)
        elif point[1] < 30:
            index = 0
        else:
            index = 1 if point[0] < 16 else 2
        groups[index].append((point, star))
    return groups


def center(group):
    points = [point for point, star in group]
    return min(points, key=lambda p: sum(dist(p, q) for q in points))


def stars(group, spectrum, luminosity):
    return [p for p, code in group if code.startswith(spectrum) and code[2:] == luminosity]


a = min(read_groups('1_27_A.txt', 2), key=len)
middle = center(a)
x, y = min(stars(a, 'M', 'III'), key=lambda p: dist(p, middle))
print(int(abs(x) * 10000), int(abs(y) * 10000))

groups = sorted(read_groups('1_27_B.txt', 3), key=lambda g: len(stars(g, 'K', 'III')))
b1 = dist(center(groups[0]), center(groups[-1]))
b2 = max(dist(p, q) for g in groups for p, q in combinations(stars(g, 'G', 'V'), 2))
print(int(b1 * 10000), int(b2 * 10000))
