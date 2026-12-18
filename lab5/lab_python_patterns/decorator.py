from lab_python_patterns.ship import Ship
from lab_python_patterns.strategy import WeatherStrategy


class ShipDecorator(Ship):
    def __init__(self, wrapped: Ship):
        self._wrapped = wrapped

    @property
    def wrapped(self) -> Ship:
        return self._wrapped

    @property
    def ship_type(self) -> str:
        return self._wrapped.ship_type

    @property
    def name(self) -> str:
        return self._wrapped.name

    @property
    def speed_kmh(self) -> float:
        return self._wrapped.speed_kmh

    @property
    def fuel_per_100km(self) -> float:
        return self._wrapped.fuel_per_100km

    @property
    def weather(self) -> WeatherStrategy:
        return self._wrapped.weather

    @weather.setter
    def weather(self, strategy: WeatherStrategy) -> None:
        self._wrapped.weather = strategy

    def effective_speed(self) -> float:
        return self._wrapped.effective_speed()

    def travel_time(self, distance_km: float) -> float:
        if distance_km < 0:
            raise ValueError("Расстояние не может быть отрицательным.")
        return round(distance_km / self.effective_speed(), 2)

    def fuel_consumption(self, distance_km: float) -> float:
        return self._wrapped.fuel_consumption(distance_km)


class TurboEngineDecorator(ShipDecorator):
    AUX_MOTOR_FUEL_PER_100KM = 40.0

    @property
    def name(self) -> str:
        return f"{self._wrapped.name} [Турбо]"

    @property
    def speed_kmh(self) -> float:
        return round(self._wrapped.speed_kmh * 1.25, 2)

    @property
    def fuel_per_100km(self) -> float:
        base = self._wrapped.fuel_per_100km
        if base == 0.0:
            return self.AUX_MOTOR_FUEL_PER_100KM
        return round(base * 1.35, 2)

    def effective_speed(self) -> float:
        return self._wrapped.effective_speed() * 1.25

    def fuel_consumption(self, distance_km: float) -> float:
        if distance_km < 0:
            raise ValueError("Расстояние не может быть отрицательным.")
        base_consumption = self._wrapped.fuel_consumption(distance_km)
        if base_consumption == 0.0:
            aux = (distance_km / 100.0) * self.AUX_MOTOR_FUEL_PER_100KM
            return round(aux * self.weather.fuel_factor(self.ship_type), 2)
        return round(base_consumption * 1.35, 2)


class EcoHullDecorator(ShipDecorator):
    @property
    def name(self) -> str:
        return f"{self._wrapped.name} [Эко-корпус]"

    @property
    def speed_kmh(self) -> float:
        return round(self._wrapped.speed_kmh * 1.10, 2)

    @property
    def fuel_per_100km(self) -> float:
        return round(self._wrapped.fuel_per_100km * 0.80, 2)

    def effective_speed(self) -> float:
        return self._wrapped.effective_speed() * 1.10

    def fuel_consumption(self, distance_km: float) -> float:
        if distance_km < 0:
            raise ValueError("Расстояние не может быть отрицательным.")
        return round(self._wrapped.fuel_consumption(distance_km) * 0.80, 2)
