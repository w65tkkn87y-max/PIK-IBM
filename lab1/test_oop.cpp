// Биквадратное уравнение A*x^4 + B*x^2 + C = 0 (C++, ООП).
// Сборка: g++ -o test_oop test_oop.cpp
// Запуск:  ./test_oop [A] [B] [C]

#include <iostream>
#include <string>
#include <sstream>
#include <vector>
#include <algorithm>
#include <cmath>

using namespace std;

class Biquadratic {
public:
    Biquadratic(double a, double b, double c) {
        this->a = a;
        this->b = b;
        this->c = c;
    }

    // Создаёт уравнение из параметров командной строки и/или ввода с клавиатуры.
    static Biquadratic fromArgs(int argc, char* argv[]) {
        double a = askCoefficient("A", argc > 1 ? argv[1] : NULL);
        double b = askCoefficient("B", argc > 2 ? argv[2] : NULL);
        double c = askCoefficient("C", argc > 3 ? argv[3] : NULL);
        return Biquadratic(a, b, c);
    }

    double getA() {
        return a;
    }

    double discriminant() {
        return b * b - 4 * a * c;
    }

    // Список действительных корней.
    vector<double> roots() {
        vector<double> result;
        double d = discriminant();
        if (d < 0) {
            return result;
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
                result.push_back(sqrt(t));
                result.push_back(-sqrt(t));
            } else if (t == 0) {
                result.push_back(0.0);
            }
        }

        sort(result.begin(), result.end());
        return result;
    }

    void print() {
        cout << a << "*x^4 + " << b << "*x^2 + " << c << " = 0" << endl;
    }

private:
    double a;
    double b;
    double c;

    // Пробует превратить строку в число.
    static bool toDouble(const string& text, double& result) {
        istringstream in(text);
        in >> result;
        return !in.fail() && in.eof();
    }

    // Возвращает коэффициент, переспрашивая, пока ввод некорректен.
    static double askCoefficient(const string& name, const char* fromCmdLine) {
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
};

int main(int argc, char* argv[]) {
    Biquadratic equation = Biquadratic::fromArgs(argc, argv);

    cout << "Уравнение: ";
    equation.print();
    if (equation.getA() == 0) {
        cout << "Коэффициент A не должен быть равен нулю." << endl;
        return 0;
    }

    cout << "Дискриминант D = " << equation.discriminant() << endl;
    vector<double> roots = equation.roots();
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
