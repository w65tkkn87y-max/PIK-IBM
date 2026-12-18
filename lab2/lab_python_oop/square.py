from lab_python_oop.rectangle import Rectangle


class Square(Rectangle):
    """Класс «Квадрат»."""

    FIGURE_TYPE = "Квадрат"

    def __init__(self, side, color):
        self.side = side
        super().__init__(side, side, color)

    def __repr__(self):
        return "{}: сторона {}, цвет {}, площадь {:.2f}".format(
            self.get_figure_type(), self.side, self.fc.color, self.area()
        )
