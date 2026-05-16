class Fraction(object):
    def __init__(self, num, den):
        if den == 0:
            raise ZeroDivisionError("Знаменатель не может быть равен нулю.")
        self.__num = num
        self.__den = den
        self.reduce()

    def __str__(self):
        return "%d/%d" % (self.__num, self.__den)

    def reduce(self):
        g = Fraction.gcd(abs(self.__num), abs(self.__den))
        self.__num //= g  # Исполняем целочисленное деление
        self.__den //= g

    @staticmethod
    def gcd(n, m):
        if m == 0:
            return n
        else:
            return Fraction.gcd(m, n % m)

    # --- Новые методы перегрузки операторов ---
    def __neg__(self):
        """Унарный минус (-frac)"""
        return Fraction(-self.__num, self.__den)

    def __invert__(self):
        """Оператор инверсии (~frac) для переворота дроби"""
        return Fraction(self.__den, self.__num)

    def __pow__(self, power):
        """Возведение в степень (frac**power)"""
        return Fraction(self.__num ** power, self.__den ** power)

    def __float__(self):
        """Приведение к float(frac)"""
        return self.__num / self.__den

    def __int__(self):
        """Приведение к int(frac)"""
        return int(self.__num // self.__den)


# --- Проверка работы ---
if __name__ == "__main__":
    frac = Fraction(7, 2)
    print(-frac)        # Выводит: -7/2
    print(~frac)        # Выводит: 2/7
    print(frac**2)      # Выводит: 49/4
    print(float(frac))  # Выводит: 3.5
    print(int(frac))    # Выводит: 3
