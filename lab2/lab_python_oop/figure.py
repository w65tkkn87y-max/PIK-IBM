from abc import ABC, abstractmethod


class Figure(ABC):
    """Абстрактный класс «Геометрическая фигура»."""

    @abstractmethod
    def area(self):
        """Вычисляет площадь фигуры."""
        pass
