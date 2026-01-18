#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zadanie 11 — aproksymacja wielomianowa metodą najmniejszych kwadratów

Zadanie:
Dla węzłów aproksymacji:
P1 = (0,4), P2 = (3,5), P3 = (6,4), P4 = (9,1), P5 = (12,2)
znaleźć funkcję aproksymującą stopnia m = 3.

Uwagi:
- Liczba punktów jest większa niż m+1, więc nie istnieje wielomian
  przechodzący dokładnie przez wszystkie punkty.
- Stosujemy metodę najmniejszych kwadratów.
- Współczynniki wyznaczamy z równań normalnych:
    (A^T A) c = A^T y
"""

import sympy as sp


def main():
    # Dane
    points = [(0, 4), (3, 5), (6, 4), (9, 1), (12, 2)]
    m = 3  # stopień wielomianu

    print("\n--- Zadanie 11: aproksymacja wielomianowa (MNK) ---")
    print("Punkty:", points)
    print("Stopień wielomianu:", m)

    # Zmienna symboliczna
    x = sp.symbols('x')

    # Współczynniki wielomianu: a0 + a1*x + a2*x^2 + a3*x^3
    a = sp.symbols('a0:%d' % (m + 1))

    # Macierz projektująca A oraz wektor y
    A = []
    y = []

    for xi, yi in points:
        A.append([xi**k for k in range(m + 1)])
        y.append(yi)

    A = sp.Matrix(A)
    y = sp.Matrix(y)

    # Równania normalne: (A^T A) c = A^T y
    ATA = A.T * A
    ATy = A.T * y

    # Rozwiązanie układu równań
    coeffs = ATA.LUsolve(ATy)

    # Budowa wielomianu aproksymującego
    P = sum(coeffs[k] * x**k for k in range(m + 1))

    print("\nWspółczynniki wielomianu:")
    for i, c in enumerate(coeffs):
        print(f"a{i} = {sp.simplify(c)}")

    print("\nWielomian aproksymujący:")
    print(P)

    print("\nPostać rozwinięta:")
    print(sp.expand(P))


if __name__ == '__main__':
    main()
