#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zadanie 5 — metoda siecznych (dużo wyjaśnień)
Równanie: f(x) = x^3 + x^2 - 3x - 3
Cel: znaleźć pierwiastek na przedziale [a,b] z dokładnością eps = 1e-4
Metoda: sieczne (secant method)
Uwagi:
- Metoda siecznych wymaga dwóch początkowych przybliżeń x0 i x1.
- Nie wymaga wiedzy o pochodnej, używa przybliżenia stycznej między punktami.
- Trzeba sprawdzić, czy f(a)*f(b) < 0 (zmiana znaku) — daje pewność istnienia pierwiastka.
"""

import math
from sympy import symbols, lambdify

def secant_method(f, x0, x1, eps=1e-4, max_iter=200):
    """
    Implementacja metody siecznych:
    - f: callable (funkcja)
    - x0, x1: dwa początkowe przybliżenia
    - eps: kryterium stopu (dla wartości funkcji lub dla zmiany x)
    - max_iter: limit iteracji
    Zwraca: (root, iterations)
    """
    print("\n=== Metoda siecznych ===")
    f0 = f(x0)
    f1 = f(x1)
    print(f"Początkowe: x0={x0}, f(x0)={f0}; x1={x1}, f(x1)={f1}")

    # Jeśli któryś z początkowych punktów już spełnia kryterium, zwracamy go
    if abs(f0) < eps:
        return x0, 0
    if abs(f1) < eps:
        return x1, 0

    for i in range(1, max_iter+1):
        denom = (f1 - f0)
        # Bezpieczeństwo: zapobiegamy dzieleniu przez zero
        if denom == 0:
            raise ZeroDivisionError("Różnica f1-f0 jest zerowa — metoda siecznych zawodzi (dzielenie przez 0).")

        # Reguła siecznych (przybliżenie stycznej przez punkty (x0,f0) i (x1,f1))
        x2 = x1 - f1 * (x1 - x0) / denom
        f2 = f(x2)

        print(f"Iteracja {i}: x_new={x2}, f(x_new)={f2}")

        # Kryterium stopu: mała wartość funkcji lub mała zmiana x
        if abs(f2) < eps or abs(x2 - x1) < eps:
            return x2, i

        # Przesuwamy punkty: (x_{n-1}, x_n) <- (x_n, x_{n+1})
        x0, f0 = x1, f1
        x1, f1 = x2, f2

    raise RuntimeError("Nie osiągnięto zbieżności w zadanym limicie iteracji.")


def main():
    # Definicja symboliczna (użyta tylko do czytelności) i konwersja do funkcji numerycznej
    x = symbols('x')
    expr = x**3 + x**2 - 3*x - 3
    f = lambdify(x, expr, 'math')  # funkcja numeryczna do szybkich obliczeń

    # Przedział poszukiwań (wg polecenia)
    a = 1.0
    b = 2.0
    eps = 1e-4

    # Sprawdzamy warunek zmiany znaku — daje gwarancję istnienia pierwiastka wewnątrz przedziału
    print(f"Sprawdzanie zmiany znaku: f(a)*f(b) = {f(a)*f(b)}")
    if f(a) * f(b) >= 0:
        raise ValueError("Brak zmiany znaku na [a,b] — metoda siecznych może nie być odpowiednia.")

    # Zwykle dobrą praktyką jest użycie końców przedziału jako dwóch punktów startowych
    x0 = a
    x1 = b

    root, iterations = secant_method(f, x0, x1, eps=eps)
    print(f"\nZnaleziony pierwiastek ≈ {root} po {iterations} iteracjach")


if __name__ == '__main__':
    main()
