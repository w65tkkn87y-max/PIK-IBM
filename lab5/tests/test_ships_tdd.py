import unittest
from unittest.mock import MagicMock

from lab_python_patterns import (
    CalmSeaStrategy,
    Corvette,
    CorvetteFactory,
    EcoHullDecorator,
    Sailboat,
    SailboatFactory,
    Steamship,
    SteamshipFactory,
    StormStrategy,
    TailwindStrategy,
    TurboEngineDecorator,
    WeatherStrategy,
)


class TestFactoryMethodTDD(unittest.TestCase):
    def test_factories_create_expected_ship_types(self):
        self.assertIsInstance(SteamshipFactory().create_ship("Байкал"), Steamship)
        self.assertIsInstance(SailboatFactory().create_ship("Седов"), Sailboat)
        self.assertIsInstance(CorvetteFactory().create_ship("Стерегущий"), Corvette)

    def test_plan_voyage_returns_consistent_metrics(self):
        plan = CorvetteFactory().plan_voyage("Гремящий", distance_km=250.0)
        self.assertEqual(plan["distance_km"], 250.0)
        self.assertEqual(plan["time_h"], 5.0)
        self.assertEqual(plan["fuel_l"], 800.0)

    def test_validation_rejects_negative_distance_and_empty_name(self):
        with self.assertRaises(ValueError):
            SteamshipFactory().create_ship("   ")
        ship = SteamshipFactory().create_ship("Ангара")
        with self.assertRaises(ValueError):
            ship.travel_time(-10.0)
        with self.assertRaises(ValueError):
            ship.fuel_consumption(-5.0)


class TestDecoratorTDD(unittest.TestCase):
    def test_turbo_decorator_increases_speed_and_fuel(self):
        base = Corvette("Стерегущий", speed_kmh=50.0, fuel_per_100km=300.0)
        turbo = TurboEngineDecorator(base)
        self.assertAlmostEqual(turbo.effective_speed(), 62.5)
        self.assertEqual(turbo.travel_time(250.0), 4.0)
        self.assertEqual(turbo.fuel_consumption(200.0), 810.0)
        self.assertIn("[Турбо]", turbo.name)

    def test_eco_hull_reduces_fuel_and_improves_speed(self):
        base = Steamship("Байкал", speed_kmh=20.0, fuel_per_100km=200.0)
        eco = EcoHullDecorator(base)
        self.assertAlmostEqual(eco.effective_speed(), 22.0)
        self.assertEqual(eco.fuel_consumption(100.0), 160.0)

    def test_stacked_decorators_compose_correctly(self):
        base = Steamship("Байкал", speed_kmh=20.0, fuel_per_100km=100.0)
        upgraded = EcoHullDecorator(TurboEngineDecorator(base))
        self.assertAlmostEqual(upgraded.effective_speed(), 27.5)
        self.assertAlmostEqual(upgraded.fuel_consumption(100.0), 108.0)

    def test_turbo_on_sailboat_uses_auxiliary_motor(self):
        sail = Sailboat("Крузенштерн", speed_kmh=20.0)
        turbo_sail = TurboEngineDecorator(sail)
        self.assertEqual(turbo_sail.fuel_consumption(100.0), 40.0)


class TestStrategyTDD(unittest.TestCase):
    def test_dynamic_weather_strategy_switching(self):
        sail = Sailboat("Крузенштерн", speed_kmh=20.0, weather=CalmSeaStrategy())
        self.assertEqual(sail.travel_time(200.0), 10.0)

        sail.weather = TailwindStrategy()
        self.assertAlmostEqual(sail.effective_speed(), 27.0)
        self.assertEqual(sail.fuel_consumption(200.0), 0.0)

        sail.weather = StormStrategy()
        self.assertAlmostEqual(sail.effective_speed(), 14.0)

    def test_storm_increases_corvette_fuel_by_40_percent(self):
        corvette = Corvette("Бойкий", speed_kmh=50.0, fuel_per_100km=200.0, weather=StormStrategy())
        self.assertEqual(corvette.fuel_consumption(100.0), 280.0)

    def test_custom_mock_weather_strategy(self):
        mock_weather = MagicMock(spec=WeatherStrategy)
        mock_weather.speed_factor.return_value = 0.5
        mock_weather.fuel_factor.return_value = 2.0

        ship = Steamship("Тест", speed_kmh=40.0, fuel_per_100km=100.0, weather=mock_weather)
        self.assertEqual(ship.travel_time(100.0), 5.0)
        self.assertEqual(ship.fuel_consumption(100.0), 200.0)
        mock_weather.speed_factor.assert_called_with("Пароход")
        mock_weather.fuel_factor.assert_called_with("Пароход")


if __name__ == "__main__":
    unittest.main()

# .venv/bin/python main.py
# .venv/bin/pytest -v
# .venv/bin/behave