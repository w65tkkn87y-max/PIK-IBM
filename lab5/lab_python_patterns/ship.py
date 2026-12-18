from abc import ABC, abstractmethod
from typing import Optional

from lab_python_patterns.strategy import CalmSeaStrategy, WeatherStrategy


class Ship(ABC):
    def __init__(
        self,
        name: str,
        speed_kmh: float,
        fuel_per_100km: float,
        weather: Optional[WeatherStrategy] = None,
    ):
        self.name = name
        self.speed_kmh = speed_kmh
        self.fuel_per_100km = fuel_per_100km
        self._weather: WeatherStrategy = weather or CalmSeaStrategy()

    @property
    @abstractmethod
    def ship_type(self) -> str:
        pass

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Название корабля не может быть пустым.")
        self._name = value.strip()

    @property
    def speed_kmh(self) -> float:
        return self._speed_kmh

    @speed_kmh.setter
    def speed_kmh(self, value: float) -> None:
        if value <= 0:
            raise ValueError("Скорость должна быть положительным числом.")
        self._speed_kmh = float(value)

    @property
    def fuel_per_100km(self) -> float:
        return self._fuel_per_100km

    @fuel_per_100km.setter
    def fuel_per_100km(self, value: float) -> None:
        if value < 0:
            raise ValueError("Расход топлива не может быть отрицательным.")
        self._fuel_per_100km = float(value)

    @property
    def weather(self) -> WeatherStrategy:
        return self._weather

    @weather.setter
    def weather(self, strategy: WeatherStrategy) -> None:
        if not isinstance(strategy, WeatherStrategy):
            raise TypeError("Ожидается объект WeatherStrategy.")
        self._weather = strategy

    def effective_speed(self) -> float:
        return self.speed_kmh * self._weather.speed_factor(self.ship_type)

    def travel_time(self, distance_km: float) -> float:
        if distance_km < 0:
            raise ValueError("Расстояние не может быть отрицательным.")
        return round(distance_km / self.effective_speed(), 2)

    def fuel_consumption(self, distance_km: float) -> float:
        if distance_km < 0:
            raise ValueError("Расстояние не может быть отрицательным.")
        base_fuel = (distance_km / 100.0) * self.fuel_per_100km
        return round(base_fuel * self._weather.fuel_factor(self.ship_type), 2)

    def __str__(self) -> str:
        return (
            f"{self.ship_type} «{self.name}» "
            f"(скорость: {self.speed_kmh:.1f} км/ч, "
            f"расход: {self.fuel_per_100km:.1f} л/100 км, "
            f"погода: {self.weather.name})"
        )


class Steamship(Ship):
    def __init__(
        self,
        name: str,
        speed_kmh: float = 28.0,
        fuel_per_100km: float = 180.0,
        boiler_count: int = 2,
        weather: Optional[WeatherStrategy] = None,
    ):
        super().__init__(name, speed_kmh, fuel_per_100km, weather)
        self._boiler_count = boiler_count

    @property
    def ship_type(self) -> str:
        return "Пароход"

    @property
    def boiler_count(self) -> int:
        return self._boiler_count


class Sailboat(Ship):
    def __init__(
        self,
        name: str,
        speed_kmh: float = 20.0,
        sail_area_m2: float = 350.0,
        weather: Optional[WeatherStrategy] = None,
    ):
        super().__init__(name, speed_kmh, 0.0, weather)
        self._sail_area_m2 = sail_area_m2

    @property
    def ship_type(self) -> str:
        return "Парусник"

    @property
    def sail_area_m2(self) -> float:
        return self._sail_area_m2


class Corvette(Ship):
    def __init__(
        self,
        name: str,
        speed_kmh: float = 50.0,
        fuel_per_100km: float = 320.0,
        displacement_t: int = 2200,
        weather: Optional[WeatherStrategy] = None,
    ):
        super().__init__(name, speed_kmh, fuel_per_100km, weather)
        self._displacement_t = displacement_t

    @property
    def ship_type(self) -> str:
        return "Корвет"

    @property
    def displacement_t(self) -> int:
        return self._displacement_t
