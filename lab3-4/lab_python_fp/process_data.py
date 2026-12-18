import json
import os
import sys

try:
    from lab_python_fp.cm_timer import cm_timer_1
    from lab_python_fp.field import field
    from lab_python_fp.gen_random import gen_random
    from lab_python_fp.print_result import print_result
    from lab_python_fp.unique import Unique
except ImportError:
    from cm_timer import cm_timer_1
    from field import field
    from gen_random import gen_random
    from print_result import print_result
    from unique import Unique

path = (
    sys.argv[1]
    if len(sys.argv) > 1
    else os.path.join(os.path.dirname(__file__), 'data_light.json')
)

with open(path, encoding='utf-8') as f:
    data = json.load(f)


@print_result
def f1(arg):
    return sorted(Unique(field(arg, 'job-name'), ignore_case=True), key=str.lower, reverse=True)


@print_result
def f2(arg):
    return list(filter(lambda x: x.lower().startswith('инженер'), arg))


@print_result
def f3(arg):
    return list(map(lambda x: f"{x} с опытом SQL", arg))


@print_result
def f4(arg):
    salaries = gen_random(len(arg), 80000, 150000)
    return [f"{job}, зарплата {salary} руб." for job, salary in zip(arg, salaries)]


if __name__ == '__main__':
    with cm_timer_1():
        f4(f3(f2(f1(data))))
