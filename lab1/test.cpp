// Биквадратное уравнение A*x^4 + B*x^2 + C = 0 (C++).
// Сборка: g++ -o test test.cpp
// Запуск:  ./test [A] [B] [C]

#include <iostream>
#include <string>
#include <sstream>
#include <vector>
#include <algorithm>
#include <cmath>

using namespace std;

// Пробует превратить строку в число.
bool toDouble(const string& text, double& result) {
    istringstream in(text);
    in >> result;
    return !in.fail() && in.eof();
}

// Возвращает коэффициент, переспрашивая, пока ввод некорректен.
double getCoefficient(const string& name, const char* fromCmdLine) {
    double value = 0;
    if (fromCmdLine != NULL) {
        if (toDouble(fromCmdLine, value)) {
            return value;
        }
        cout << "Некорректное значение коэффициента " << name << "." << endl;
    }
    string text;
    while (true) {
        cout << "Введите коэффициент " << name << ": ";
        getline(cin, text);
        if (toDouble(text, value)) {
            return value;
        }
        cout << "Некорректное значение. Повторите ввод." << endl;
    }
}

// Действительные корни уравнения.
vector<double> solve(double a, double b, double c, double& d) {
    vector<double> roots;
    d = b * b - 4 * a * c;
    if (d < 0) {
        return roots;
    }

    // замена t = x^2
    vector<double> ts;
    ts.push_back((-b + sqrt(d)) / (2 * a));
    if (d > 0) {
        ts.push_back((-b - sqrt(d)) / (2 * a));
    }

    int n = ts.size();
    for (int i = 0; i < n; i++) {
        double t = ts[i];
        if (t > 0) {
            roots.push_back(sqrt(t));
            roots.push_back(-sqrt(t));
        } else if (t == 0) {
            roots.push_back(0.0);
        }
    }

    sort(roots.begin(), roots.end());
    return roots;
}

int main(int argc, char* argv[]) {
    double a = getCoefficient("A", argc > 1 ? argv[1] : NULL);
    double b = getCoefficient("B", argc > 2 ? argv[2] : NULL);
    double c = getCoefficient("C", argc > 3 ? argv[3] : NULL);

    cout << "Уравнение: " << a << "*x^4 + " << b << "*x^2 + " << c << " = 0" << endl;
    if (a == 0) {
        cout << "Коэффициент A не должен быть равен нулю." << endl;
        return 0;
    }

    double d = 0;
    vector<double> roots = solve(a, b, c, d);
    cout << "Дискриминант D = " << d << endl;
    if (roots.empty()) {
        cout << "Действительных корней нет." << endl;
    } else {
        int count = roots.size();
        cout << "Количество корней: " << count << endl;
        for (int i = 0; i < count; i++) {
            cout << "x" << (i + 1) << " = " << roots[i] << endl;
        }
    }
    return 0;
}
