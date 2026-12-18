import math
import unittest

from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square


class TestFigures(unittest.TestCase):

    def test_rectangle_area(self):
        self.assertEqual(Rectangle(3, 4, "синий").area(), 12)

    def test_circle_area(self):
        self.assertAlmostEqual(Circle(2, "зеленый").area(), 4 * math.pi)

    def test_square_area(self):
        self.assertEqual(Square(5, "красный").area(), 25)

    def test_color(self):
        self.assertEqual(Square(5, "красный").fc.color, "красный")

    def test_figure_type(self):
        self.assertEqual(Rectangle.get_figure_type(), "Прямоугольник")
        self.assertEqual(Circle.get_figure_type(), "Круг")
        self.assertEqual(Square.get_figure_type(), "Квадрат")


if __name__ == "__main__":
    unittest.main()
