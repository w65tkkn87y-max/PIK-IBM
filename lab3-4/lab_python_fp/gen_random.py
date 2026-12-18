import random


def gen_random(num_count, begin, end):
    first_odd = begin if begin % 2 != 0 else begin + 1
    if first_odd > end:
        raise ValueError("В заданном диапазоне нет нечётных чисел.")
    for _ in range(num_count):
        yield random.randrange(first_odd, end + 1, 2)


if __name__ == '__main__':
    print("gen_random(5, 1, 3):", list(gen_random(5, 1, 3)))
    print("gen_random(8, 2, 12):", list(gen_random(8, 2, 12)))
    print("gen_random(6, 10, 30):", list(gen_random(6, 10, 30)))
