#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zadanie 6 — metoda falsi (regula falsi) z objaśnieniami
Równanie: 3x - cos(x) - 1 = 0
Cel: znaleźć pierwiastek z dokładnością eps = 1e-5
Metoda: Regula falsi (fałszywa pozycja) — wariant metody siecznych, zachowujący brzeg przedziału
Uwagi:
- Wymagany warunek: f(a)*f(b) < 0
- Algorytm znajduje punkt przecięcia prostej łączącej (a,f(a)) i (b,f(b)) z osią OX,
  po czym aktualizuje przedział zachowując zmianę znaku.
"""

import math
from sympy import symbols, cos, lambdify

def false_position(f, a, b, eps=1e-5, max_iter=500):
    """Implementacja reguły falsi (regula falsi)."""
    print("\n=== Metoda falsi (regula falsi) ===")
    fa = f(a); fb = f(b)
    print(f"Start: a={a}, f(a)={fa}; b={b}, f(b)={fb}")

    if fa * fb >= 0:
        raise ValueError("Brak zmiany znaku na przedziale - metoda falsi nie może być zastosowana.")

    for i in range(1, max_iter+1):
        # Punkt przecięcia prostej z osią OX (wzór reguły falsi):
        x = (a*fb - b*fa) / (fb - fa)
        fx = f(x)

        print(f"Iteracja {i}: x={x}, f(x)={fx}")

        # Jeśli wartość funkcji w x jest już wystarczająco mała — zakończ
        if abs(fx) < eps:
            return x, i

        # Aktualizacja przedziału: zachowujemy podprzedział, w którym funkcja zmienia znak
        if fa * fx < 0:
            b, fb = x, fx  # zmiana znaku występuje między a i x
        else:
            a, fa = x, fx  # zmiana znaku występuje między x i b

    raise RuntimeError("Nie osiągnięto zbieżności w limicie iteracji.")


def main():
    x = symbols('x')
    expr = 3*x - cos(x) - 1
    f = lambdify(x, expr, 'math')

    a = 0.25
    b = 0.75
    eps = 1e-5

    print(f"Sprawdzanie zmiany znaku: f(a)*f(b) = {f(a)*f(b)}")
    if f(a) * f(b) >= 0:
        raise ValueError("Brak zmiany znaku - metoda falsi nie może być zastosowana.")

    root, iterations = false_position(f, a, b, eps=eps)
    print(f"\nZnaleziony pierwiastek ≈ {root} po {iterations} iteracjach")


if __name__ == '__main__':
    main()
