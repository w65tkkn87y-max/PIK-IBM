from lab_python_oop.figure import Figure
from lab_python_oop.color import FigureColor


class Rectangle(Figure):
    """Класс «Прямоугольник»."""

    FIGURE_TYPE = "Прямоугольник"

    @classmethod
    def get_figure_type(cls):
        return cls.FIGURE_TYPE

    def __init__(self, width, height, color):
        self.width = width
        self.height = height
        self.fc = FigureColor()
        self.fc.color = color

    def area(self):
        return self.width * self.height

    def __repr__(self):
        return "{}: ширина {}, высота {}, цвет {}, площадь {:.2f}".format(
            self.get_figure_type(), self.width, self.height, self.fc.color, self.area()
        )
