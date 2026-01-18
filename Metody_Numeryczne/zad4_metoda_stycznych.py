# ============================================================
#  Zadanie 4 – metoda stycznych (Newtona)
#  Równanie: sin(x) – 1/2 x = 0
#  Cel: znalezienie dodatniego pierwiastka równania
#
#  Metoda Newtona używa wzoru:
#        x_{n+1} = x_n - f(x_n) / f'(x_n)
#
#  Wymaga:
#   - funkcji f(x)
#   - pochodnej f'(x)
#   - dobrego punktu startowego x0
#
#  Wybór x0 opiera się na teście: f(x0) * f''(x0) > 0
#  Test gwarantuje zbieżność metody w odpowiednią stronę.
# ============================================================

import math
from sympy import Symbol

x = Symbol('x')


def newton(f, df, x0, eps):
    """
    Implementacja metody stycznych (Newtona).
    f  – funkcja
    df – pochodna funkcji
    x0 – punkt startowy
    eps – żądana dokładność

    Zwraca:
        przybliżony pierwiastek równania
    """
    print("\n=== Metoda Newtona ===")
    x = x0  # bieżący punkt startowy
    iteration = 0

    while True:
        iteration += 1

        # ------------------------------------------------------
        # Obliczamy następne przybliżenie według wzoru Newtona:
        # x_new = x - f(x) / f'(x)
        # ------------------------------------------------------
        x_new = x - f(x) / df(x)

        print(f"Iteracja {iteration}: x = {x_new}")

        # ------------------------------------------------------
        # Sprawdzamy, czy różnica pomiędzy kolejnymi wartościami
        # jest mniejsza od zadanej dokładności eps.
        # Jeśli tak — kończymy iteracje.
        # ------------------------------------------------------
        if abs(x_new - x) < eps:
            return x_new

        # przechodzimy do kolejnej iteracji
        x = x_new


# Definicja funkcji z zadania
f4 = lambda x: math.sin(x) - 0.5 * x
df4 = lambda x: math.cos(x) - 0.5   # pochodna
d2f4 = lambda x: -math.sin(x)       # druga pochodna

# Przedział, w którym podejrzewamy pierwiastek
a = 1.0
b = 3.0

# --------------------------------------------------------------
# Sprawdzamy warunek zmian znaku:
# f(a) * f(b) < 0  → w przedziale istnieje pierwiastek
# --------------------------------------------------------------
if f4(a) * f4(b) >= 0:
    raise ValueError("f(a)*f(b) >= 0 — równanie może nie mieć pierwiastka na [a,b]!")

# --------------------------------------------------------------
# Wybór punktu startowego x0.
# Używamy zasady:
#     f(x0) * f''(x0) > 0
#
# Jeśli spełnione dla a → wybieramy a
# Jeśli spełnione dla b → wybieramy b
# --------------------------------------------------------------
if f4(a) * d2f4(a) > 0:
    x0 = a
elif f4(b) * d2f4(b) > 0:
    x0 = b
else:
    raise ValueError("Nie można wybrać x0 — warunek f(x0)*f''(x0)>0 nie jest spełniony.")

print(f"Wybrany punkt startowy x0 = {x0}")

# Uruchamiamy metodę Newtona
root4 = newton(f4, df4, x0, 0.01)

print(f"\nPierwiastek zadania 4 = {root4}")
