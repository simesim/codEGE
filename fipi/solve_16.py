# F(247563) = 247566 * F(247560).
# F(247560) = 247563 * F(247557).
# После сокращения гигантские значения F вычислять не нужно.
from fractions import Fraction

answer = (Fraction(247566, 519) - 477) * 247563
print(answer)
