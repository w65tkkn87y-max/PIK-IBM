import numpy as np

from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square

N = 15  # номер варианта по списку группы


def main():
    r = Rectangle(N, N, "синий")
    c = Circle(N, "зеленый")
    s = Square(N, "красный")
    print(r)
    print(c)
    print(s)

    # вызов метода внешнего пакета numpy, установленного через pip
    areas = np.array([r.area(), c.area(), s.area()])
    print("Суммарная площадь фигур (numpy.sum): {:.2f}".format(np.sum(areas)))


if __name__ == "__main__":
    main()
