class Ship:
    def __init__(self, title, ship_type, speed, fuel_rate=None):
        self.title = title
        self.ship_type = ship_type
        self.speed = speed
        self.fuel_rate = fuel_rate


class Steamship(Ship):
    def __init__(self, title, speed, fuel_rate):
        super().__init__(title, 'пароход', speed, fuel_rate)


class Sailboat(Ship):
    def __init__(self, title, speed):
        super().__init__(title, 'парусник', speed, None)


class Corvette(Ship):
    def __init__(self, title, speed, fuel_rate):
        super().__init__(title, 'корвет', speed, fuel_rate)


def _get_value(item, key):
    if isinstance(item, dict):
        return item.get(key)
    return getattr(item, key, None)


def field(items, *args):
    assert len(args) > 0
    for item in items:
        if len(args) == 1:
            value = _get_value(item, args[0])
            if value is not None:
                yield value
        else:
            record = {}
            for key in args:
                value = _get_value(item, key)
                if value is not None:
                    record[key] = value
            if record:
                yield record


if __name__ == '__main__':
    ships = [
        Steamship('Пароход «Байкал»', 18, 120),
        Sailboat('Парусник «Крузенштерн»', 14),
        Corvette('Корвет «Стерегущий»', 27, 240),
        Ship(None, None, None, None),
    ]

    print("Один аргумент ('title'):")
    print(list(field(ships, 'title')))

    print("\nНесколько аргументов ('title', 'fuel_rate'):")
    print(list(field(ships, 'title', 'fuel_rate')))

    print("\nНесколько аргументов ('title', 'ship_type', 'speed'):")
    print(list(field(ships, 'title', 'ship_type', 'speed')))
