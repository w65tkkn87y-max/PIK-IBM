from abc import ABC, abstractmethod


class WeatherStrategy(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def speed_factor(self, ship_type: str) -> float:
        pass

    @abstractmethod
    def fuel_factor(self, ship_type: str) -> float:
        pass


class CalmSeaStrategy(WeatherStrategy):
    @property
    def name(self) -> str:
        return "Штиль"

    def speed_factor(self, ship_type: str) -> float:
        return 1.0

    def fuel_factor(self, ship_type: str) -> float:
        return 1.0


class TailwindStrategy(WeatherStrategy):
    @property
    def name(self) -> str:
        return "Попутный ветер"

    def speed_factor(self, ship_type: str) -> float:
        if ship_type == "Парусник":
            return 1.35
        return 1.10

    def fuel_factor(self, ship_type: str) -> float:
        return 0.90


class StormStrategy(WeatherStrategy):
    @property
    def name(self) -> str:
        return "Шторм"

    def speed_factor(self, ship_type: str) -> float:
        return 0.70

    def fuel_factor(self, ship_type: str) -> float:
        return 1.40
