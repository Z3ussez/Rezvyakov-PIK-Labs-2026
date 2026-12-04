import sys
import math


def get_coef(index, name):
    # сначала пробуем взять из командной строки
    if len(sys.argv) > index:
        s = sys.argv[index]
    else:
        s = input("Введите коэффициент " + name + ": ")

    while True:
        try:
            value = float(s)
            return value
        except ValueError:
            print("Ошибка: коэффициент " + name + " введен неверно")
            s = input("Введите коэффициент " + name + " еще раз: ")


def get_roots(a, b, c):
    roots = []

    if a == 0:
        if b == 0:
            return roots, None
        t_list = [-c / b]
        d = None
    else:
        d = b * b - 4 * a * c
        if d < 0:
            t_list = []
        elif d == 0:
            t_list = [-b / (2 * a)]
        else:
            t1 = (-b + math.sqrt(d)) / (2 * a)
            t2 = (-b - math.sqrt(d)) / (2 * a)
            t_list = [t1, t2]

    for t in t_list:
        if t > 0:
            x = math.sqrt(t)
            if x not in roots:
                roots.append(x)
            if -x not in roots:
                roots.append(-x)
        elif t == 0:
            if 0.0 not in roots:
                roots.append(0.0)

    return roots, d


def main():
    print("Решение биквадратного уравнения A*x^4 + B*x^2 + C = 0")
    a = get_coef(1, "A")
    b = get_coef(2, "B")
    c = get_coef(3, "C")

    if a == 0 and b == 0:
        print("A и B равны нулю, это не уравнение")
        return

    roots, d = get_roots(a, b, c)

    if d is not None:
        print("Дискриминант D =", d)
    else:
        print("A = 0, решаем как B*x^2 + C = 0")

    if len(roots) == 0:
        print("Действительных корней нет")
    else:
        roots.sort()
        print("Количество корней:", len(roots))
        for i in range(len(roots)):
            print("x" + str(i + 1) + " =", roots[i])


if __name__ == "__main__":
    main()

# python biquadratic.py 1 -5 4
