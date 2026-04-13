import math
from datetime import date, timedelta
# Task 1
class Number:
    def __init__(self, value):

        self.value = value

    #Like you wanted , every operation is function >:>
    def __add__(self, other):

        return Number(self.value + other.value)

    def __sub__(self, other):

        return Number(self.value - other.value)

    def __mul__(self, other):

        return Number(self.value * other.value)

    def __truediv__(self, other):

        if other.value == 0:
            raise ZeroDivisionError("Division by zero")
        return Number(self.value / other.value)

    def __str__(self):
        return str(self.value)




# Task 2
class Fraction:
    def __init__(self, numerator, denominator):

        if denominator == 0:
            raise ValueError("Denominator cannot be zero")

        self.numerator = numerator
        self.denominator = denominator
        self._simplify()

    def _simplify(self):
        gcd = math.gcd(self.numerator, self.denominator)
        self.numerator //= gcd
        self.denominator //= gcd

    def __add__(self, other):
        num = self.numerator * other.denominator + other.numerator * self.denominator
        den = self.denominator * other.denominator
        return Fraction(num, den)

    def __sub__(self, other):
        num = self.numerator * other.denominator - other.numerator * self.denominator
        den = self.denominator * other.denominator
        return Fraction(num, den)

    def __mul__(self, other):
        return Fraction(self.numerator * other.numerator,
                        self.denominator * other.denominator)

    def __truediv__(self, other):
        return Fraction(self.numerator * other.denominator,
                        self.denominator * other.numerator)

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"
#Task 3

class Library:
    def __init__(self, name, address, books_count):
        self.name = name
        self.address = address
        self.books_count = books_count

    def __add__(self, value):
        return Library(self.name, self.address, self.books_count + value)

    def __sub__(self, value):
        return Library(self.name, self.address, self.books_count - value)

    def __iadd__(self, value):
        self.books_count += value
        return self

    def __isub__(self, value):
        self.books_count -= value
        return self


    def __lt__(self, other):
        return self.books_count < other.books_count

    def __gt__(self, other):
        return self.books_count > other.books_count

    def __le__(self, other):
        return self.books_count <= other.books_count

    def __ge__(self, other):
        return self.books_count >= other.books_count

    def __eq__(self, other):
        return self.books_count == other.books_count

    def __ne__(self, other):
        return self.books_count != other.books_count

    def __str__(self):
        return f"{self.name} ({self.books_count} books)"


# Task 4
class Date:
    def __init__(self, day, month, year):
        self.date = date(year, month, day)

    def __sub__(self, other):
        return abs((self.date - other.date).days)

    def __add__(self, days):
        new_date = self.date + timedelta(days=days)
        return Date(new_date.day, new_date.month, new_date.year)

    def __str__(self):
        return self.date.strftime("%d-%m-%Y")

# Task 1
a = Number(10)
b = Number(5)
print(a + b)

# Task 2
f1 = Fraction(1, 2)
f2 = Fraction(3, 4)
print(f1 + f2)

# Task 3
lib1 = Library("Central", "Main Str", 1000)
lib2 = Library("City", "Second Str", 500)

lib1 += 200
print(lib1)

print(lib1 > lib2)

# Task 4
d1 = Date(1, 1, 2020)
d2 = Date(10, 1, 2020)

print(d2 - d1)
print(d1 + 30)