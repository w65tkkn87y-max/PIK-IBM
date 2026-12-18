from abc import ABC, abstractmethod
from typing import Optional

from lab_python_patterns.ship import Corvette, Sailboat, Ship, Steamship
from lab_python_patterns.strategy import WeatherStrategy


class ShipFactory(ABC):
    @abstractmethod
    def create_ship(
        self, name: str, weather: Optional[WeatherStrategy] = None
    ) -> Ship:
        pass

    def plan_voyage(
        self,
        name: str,
        distance_km: float,
        weather: Optional[WeatherStrategy] = None,
    ) -> dict:
        ship = self.create_ship(name, weather=weather)
        return {
            "ship": ship,
            "distance_km": distance_km,
            "time_h": ship.travel_time(distance_km),
            "fuel_l": ship.fuel_consumption(distance_km),
        }


class SteamshipFactory(ShipFactory):
    def create_ship(
        self, name: str, weather: Optional[WeatherStrategy] = None
    ) -> Ship:
        return Steamship(name=name, weather=weather)


class SailboatFactory(ShipFactory):
    def create_ship(
        self, name: str, weather: Optional[WeatherStrategy] = None
    ) -> Ship:
        return Sailboat(name=name, weather=weather)


class CorvetteFactory(ShipFactory):
    def create_ship(
        self, name: str, weather: Optional[WeatherStrategy] = None
    ) -> Ship:
        return Corvette(name=name, weather=weather)
