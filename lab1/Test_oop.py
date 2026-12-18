"""Биквадратное уравнение A*x^4 + B*x^2 + C = 0. ООП-стиль.

Запуск: python Test_oop.py [A] [B] [C]
"""

import sys
import math


class Biquadratic:
    """Биквадратное уравнение a*x^4 + b*x^2 + c = 0."""

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    @staticmethod
    def ask_coefficient(name, value):
        """Возвращает коэффициент числом, переспрашивая, пока ввод некорректен."""
        while True:
            try:
                return float(value)
            except (TypeError, ValueError):
                if value is not None:
                    print("Некорректное значение коэффициента " + name + ".")
                value = input("Введите коэффициент " + name + ": ")

    @classmethod
    def from_args(cls, args):
        """Создаёт уравнение из параметров командной строки и/или ввода с клавиатуры."""
        a = cls.ask_coefficient("A", args[0] if len(args) > 0 else None)
        b = cls.ask_coefficient("B", args[1] if len(args) > 1 else None)
        c = cls.ask_coefficient("C", args[2] if len(args) > 2 else None)
        return cls(a, b, c)

    def discriminant(self):
        return self.b * self.b - 4 * self.a * self.c

    def roots(self):
        """Список действительных корней."""
        d = self.discriminant()
        if d < 0:
            return []

        ts = [(-self.b + math.sqrt(d)) / (2 * self.a)]
        if d > 0:
            ts.append((-self.b - math.sqrt(d)) / (2 * self.a))

        result = []
        for t in ts:
            if t > 0:
                result.append(math.sqrt(t))
                result.append(-math.sqrt(t))
            elif t == 0:
                result.append(0.0)

        result.sort()
        return result

    def __str__(self):
        return "{}*x^4 + {}*x^2 + {} = 0".format(self.a, self.b, self.c)


def main():
    equation = Biquadratic.from_args(sys.argv[1:])
    print("Уравнение:", equation)
    if equation.a == 0:
        print("Коэффициент A не должен быть равен нулю.")
        return

    print("Дискриминант D =", equation.discriminant())
    roots = equation.roots()
    if not roots:
        print("Действительных корней нет.")
    else:
        print("Количество корней:", len(roots))
        for i, x in enumerate(roots, 1):
            print("x{} = {:g}".format(i, x))


if __name__ == "__main__":
    main()
