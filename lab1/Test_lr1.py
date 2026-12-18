import sys
import math

def get_coefficient(name, value):
    while True:
        try:
            return float(value)
        except (TypeError, ValueError):
            if value is not None:
                print("Некорректное значение коэффициента " + name + ".")
            value = input("Введите коэффициент " + name + ": ")

def solve(a, b, c):
    d = b * b - 4 * a * c
    if d < 0:
        return d, []
    ts = [(-b + math.sqrt(d)) / (2 * a)]
    if d > 0:
        ts.append((-b - math.sqrt(d)) / (2 * a))

    roots = []
    for t in ts:
        if t > 0:
            roots.append(math.sqrt(t))
            roots.append(-math.sqrt(t))
        elif t == 0:
            roots.append(0.0)

    roots.sort()
    return d, roots


def main():
    args = sys.argv[1:]
    a = get_coefficient("A", args[0] if len(args) > 0 else None)
    b = get_coefficient("B", args[1] if len(args) > 1 else None)
    c = get_coefficient("C", args[2] if len(args) > 2 else None)

    print("Уравнение: {}*x^4 + {}*x^2 + {} = 0".format(a, b, c))
    if a == 0:
        print("Коэффициент A не должен быть равен нулю.")
        return

    d, roots = solve(a, b, c)
    print("Дискриминант D =", d)
    if not roots:
        print("Действительных корней нет.")
    else:
        print("Количество корней:", len(roots))
        for i, x in enumerate(roots, 1):
            print("x{} = {:g}".format(i, x))


if __name__ == "__main__":
    main()
