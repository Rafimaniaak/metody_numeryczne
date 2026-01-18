#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zadanie 8 — metoda prostokątów środkowych (całkowanie numeryczne) z objaśnieniami
Zadanie: obliczyć ∫_1^4 (0.06 x^2 + 2) dx przy użyciu metody prostokątów środkowych
Parametry: n = 3 podprzedziały (stąd h = 1)
Uwagi:
- Metoda środkowych prostokątów używa wartości funkcji w punktach środkowych podprzedziałów.
- Porównujemy wynik z całką analityczną (łatwo obliczalną).
"""

import math
from sympy import symbols, lambdify, S

def midpoint_composite(f, a, b, n):
    """Złożona metoda prostokątów środkowych."""
    if n <= 0 or not isinstance(n, int):
        raise ValueError("n musi być dodatnią liczbą całkowitą.")
    h = (b - a) / n
    mids = [a + (i+0.5)*h for i in range(n)]
    return h * sum(f(xm) for xm in mids)


def main():
    x = symbols('x')
    expr = S('0.06')*x**2 + 2
    f = lambdify(x, expr, 'math')

    a = 1.0
    b = 4.0
    n = 3  # zadane

    print("\n--- Zadanie 8: metoda prostokątów środkowych ---")
    print(f"Przedział: [{a}, {b}], liczba podprzedziałów n = {n}")

    approx = midpoint_composite(f, a, b, n)
    # Całka analityczna: ∫ (0.06 x^2 + 2) dx = 0.02 x^3 + 2 x
    exact = (0.02 * b**3 + 2*b) - (0.02 * a**3 + 2*a)

    # Punkty środkowe, dla jasności wypisujemy je
    h = (b - a) / n
    mids = [a + (i+0.5)*h for i in range(n)]

    print(f"Punkty środkowe: {mids}")
    print(f"Przybliżenie (prostokąty środkowe): {approx}")
    print(f"Wartość dokładna (analitycznie): {exact}")
    print(f"Błąd bezwzględny: {abs(exact - approx)}")


if __name__ == '__main__':
    main()
