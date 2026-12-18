from behave import given, then, when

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

FACTORIES = {
    "Пароход": SteamshipFactory,
    "Парусник": SailboatFactory,
    "Корвет": CorvetteFactory,
}

STRATEGIES = {
    "Штиль": CalmSeaStrategy,
    "Попутный ветер": TailwindStrategy,
    "Шторм": StormStrategy,
}


@given('выбрана фабрика для типа "{ship_type}"')
def step_select_factory(context, ship_type):
    context.factory = FACTORIES[ship_type]()


@given('я создаю корабль с названием "{name}"')
@when('я создаю корабль с названием "{name}"')
def step_create_ship(context, name):
    context.ship = context.factory.create_ship(name)


@when('я устанавливаю на корабль модификацию "{upgrade}"')
def step_apply_decorator(context, upgrade):
    if upgrade == "Турбонаддув":
        context.ship = TurboEngineDecorator(context.ship)
    elif upgrade == "Эко-корпус":
        context.ship = EcoHullDecorator(context.ship)
    else:
        raise ValueError(f"Неизвестная модификация: {upgrade}")


@when('я устанавливаю погодную стратегию "{weather_name}"')
def step_set_weather(context, weather_name):
    context.ship.weather = STRATEGIES[weather_name]()


@then('тип корабля должен быть "{expected_type}"')
def step_check_type(context, expected_type):
    assert context.ship.ship_type == expected_type, (
        f"Ожидался тип {expected_type}, получен {context.ship.ship_type}"
    )


@then('эффективная скорость должна быть {expected_speed:g} км/ч')
def step_check_speed(context, expected_speed):
    actual = round(context.ship.effective_speed(), 2)
    assert abs(actual - expected_speed) < 1e-2, (
        f"Ожидалась скорость {expected_speed}, получена {actual}"
    )


@then('время перехода на {distance:g} км должно составить {expected_time:g} ч')
def step_check_time(context, distance, expected_time):
    actual = context.ship.travel_time(distance)
    assert abs(actual - expected_time) < 1e-2, (
        f"Ожидалось время {expected_time}, получено {actual}"
    )


@then('расход топлива на {distance:g} км должен составить {expected_fuel:g} л')
def step_check_fuel(context, distance, expected_fuel):
    actual = context.ship.fuel_consumption(distance)
    assert abs(actual - expected_fuel) < 1e-2, (
        f"Ожидался расход {expected_fuel}, получен {actual}"
    )
