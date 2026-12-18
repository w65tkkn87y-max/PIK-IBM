class Unique(object):
    def __init__(self, items, **kwargs):
        self._iterator = iter(items)
        self._ignore_case = bool(kwargs.get('ignore_case', True))
        self._seen = set()

    def __next__(self):
        while True:
            item = next(self._iterator)
            key = item.lower() if (self._ignore_case and isinstance(item, str)) else item
            if key not in self._seen:
                self._seen.add(key)
                return item

    def __iter__(self):
        return self


if __name__ == '__main__':
    try:
        from lab_python_fp.gen_random import gen_random
    except ImportError:
        from gen_random import gen_random

    data_nums = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print("Список чисел:", list(Unique(data_nums)))

    data_gen = gen_random(10, 1, 9)
    print("Из генератора gen_random(10, 1, 9):", list(Unique(data_gen)))

    data_str = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    print("Строки (вариант U1, ignore_case=True):", list(Unique(data_str)))
    print("Строки (ignore_case=False):", list(Unique(data_str, ignore_case=False)))

    ships = ['Пароход', 'пароход', 'Корвет', 'КОРВЕТ', 'Парусник']
    print("Корабли (вариант U1):", list(Unique(ships)))
