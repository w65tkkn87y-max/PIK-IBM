from tabulate import tabulate

from lab_python_patterns import (
    CalmSeaStrategy,
    CorvetteFactory,
    EcoHullDecorator,
    SailboatFactory,
    SteamshipFactory,
    StormStrategy,
    TailwindStrategy,
    TurboEngineDecorator,
)


def main():
    distance = 500.0
    print(f"=== Расчёт перехода флота на расстояние {distance:.0f} км (Вариант 15) ===\n")

    steamship = SteamshipFactory().create_ship("Байкал", weather=CalmSeaStrategy())
    sailboat = SailboatFactory().create_ship("Крузенштерн", weather=TailwindStrategy())
    corvette = CorvetteFactory().create_ship("Стерегущий", weather=StormStrategy())

    turbo_corvette = TurboEngineDecorator(
        CorvetteFactory().create_ship("Стерегущий", weather=CalmSeaStrategy())
    )
    eco_turbo_steamship = EcoHullDecorator(
        TurboEngineDecorator(
            SteamshipFactory().create_ship("Байкал", weather=CalmSeaStrategy())
        )
    )

    fleet = [steamship, sailboat, corvette, turbo_corvette, eco_turbo_steamship]

    headers = [
        "Тип",
        "Название и модификации",
        "Погода (Стратегия)",
        "Эфф. скорость (км/ч)",
        "Время (ч)",
        "Топливо (л)",
    ]
    rows = [
        [
            ship.ship_type,
            ship.name,
            ship.weather.name,
            f"{ship.effective_speed():.2f}",
            f"{ship.travel_time(distance):.2f}",
            f"{ship.fuel_consumption(distance):.2f}",
        ]
        for ship in fleet
    ]
    print(tabulate(rows, headers=headers, tablefmt="grid"))

    print("\n=== Смена погодной стратегии для парусника «Крузенштерн» ===")
    for strategy in (CalmSeaStrategy(), TailwindStrategy(), StormStrategy()):
        sailboat.weather = strategy
        print(
            f"  {strategy.name:<16} -> скорость: {sailboat.effective_speed():5.2f} км/ч, "
            f"время: {sailboat.travel_time(distance):5.2f} ч, "
            f"топливо: {sailboat.fuel_consumption(distance):.2f} л"
        )


if __name__ == "__main__":
    main()
