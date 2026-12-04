import sys
import math


class BiquadraticEquation:

    def __init__(self):
        self.a = 0.0
        self.b = 0.0
        self.c = 0.0
        self.d = None
        self.roots = []

    def read_coef(self, index, name):
        if len(sys.argv) > index:
            s = sys.argv[index]
        else:
            s = input("Введите коэффициент " + name + ": ")

        while True:
            try:
                return float(s)
            except ValueError:
                print("Ошибка: коэффициент " + name + " введен неверно")
                s = input("Введите коэффициент " + name + " еще раз: ")

    def read_all(self):
        self.a = self.read_coef(1, "A")
        self.b = self.read_coef(2, "B")
        self.c = self.read_coef(3, "C")

    def add_root(self, x):
        if x not in self.roots:
            self.roots.append(x)

    def roots_from_t(self, t):
        if t > 0:
            self.add_root(math.sqrt(t))
            self.add_root(-math.sqrt(t))
        elif t == 0:
            self.add_root(0.0)

    def solve(self):
        self.roots = []
        a, b, c = self.a, self.b, self.c

        if a == 0:
            if b != 0:
                self.roots_from_t(-c / b)
            return

        self.d = b * b - 4 * a * c
        if self.d == 0:
            self.roots_from_t(-b / (2 * a))
        elif self.d > 0:
            self.roots_from_t((-b + math.sqrt(self.d)) / (2 * a))
            self.roots_from_t((-b - math.sqrt(self.d)) / (2 * a))

    def print_result(self):
        if self.a == 0 and self.b == 0:
            print("A и B равны нулю, это не уравнение")
            return

        if self.d is not None:
            print("Дискриминант D =", self.d)
        else:
            print("A = 0, решаем как B*x^2 + C = 0")

        if len(self.roots) == 0:
            print("Действительных корней нет")
        else:
            self.roots.sort()
            print("Количество корней:", len(self.roots))
            for i in range(len(self.roots)):
                print("x" + str(i + 1) + " =", self.roots[i])


def main():
    print("Решение биквадратного уравнения A*x^4 + B*x^2 + C = 0 (ООП)")
    eq = BiquadraticEquation()
    eq.read_all()
    eq.solve()
    eq.print_result()


if __name__ == "__main__":
    main()
