#include <iostream>
#include <string>
#include <vector>
#include <cmath>
#include <algorithm>
#include <cstdlib>

using namespace std;
bool isNumber(const string& s, double& result)
{
    if (s.empty())
        return false;
    char* end;
    result = strtod(s.c_str(), &end);
    return *end == '\0';
}

double getCoef(int argc, char* argv[], int index, string name)
{
    string s;
    if (argc > index)
        s = argv[index];
    else
    {
        cout << "Введите коэффициент " << name << ": ";
        if (!(cin >> s))
            exit(1);
    }

    while (true)
    {
        double value;
        if (isNumber(s, value))
            return value;
        cout << "Ошибка: коэффициент " << name << " введен неверно" << endl;
        cout << "Введите коэффициент " << name << " еще раз: ";
        if (!(cin >> s))
            exit(1);
    }
}

void addRoots(vector<double>& roots, double t)
{
    if (t > 0)
    {
        double x = sqrt(t);
        if (find(roots.begin(), roots.end(), x) == roots.end())
            roots.push_back(x);
        if (find(roots.begin(), roots.end(), -x) == roots.end())
            roots.push_back(-x);
    }
    else if (t == 0)
    {
        if (find(roots.begin(), roots.end(), 0.0) == roots.end())
            roots.push_back(0.0);
    }
}

int main(int argc, char* argv[])
{
    cout << "Решение биквадратного уравнения A*x^4 + B*x^2 + C = 0 (C++)" << endl;
    double a = getCoef(argc, argv, 1, "A");
    double b = getCoef(argc, argv, 2, "B");
    double c = getCoef(argc, argv, 3, "C");

    vector<double> roots;

    if (a == 0)
    {
        if (b == 0)
        {
            cout << "A и B равны нулю, это не уравнение" << endl;
            return 0;
        }
        cout << "A = 0, решаем как B*x^2 + C = 0" << endl;
        addRoots(roots, -c / b);
    }
    else
    {
        double d = b * b - 4 * a * c;
        cout << "Дискриминант D = " << d << endl;
        if (d == 0)
            addRoots(roots, -b / (2 * a));
        else if (d > 0)
        {
            addRoots(roots, (-b + sqrt(d)) / (2 * a));
            addRoots(roots, (-b - sqrt(d)) / (2 * a));
        }
    }

    if (roots.size() == 0)
        cout << "Действительных корней нет" << endl;
    else
    {
        sort(roots.begin(), roots.end());
        cout << "Количество корней: " << roots.size() << endl;
        for (size_t i = 0; i < roots.size(); i++)
            cout << "x" << i + 1 << " = " << roots[i] << endl;
    }

    return 0;
}
