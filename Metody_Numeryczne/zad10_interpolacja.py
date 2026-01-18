#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zadanie 10 — interpolacja wielomianowa (Lagrange)

Zadanie:
Dla zestawu węzłów interpolacji:
P1 = (1, 5), P2 = (2, 7), P3 = (3, 6)
znaleźć funkcję interpolującą.

Uwagi:
- Dla trzech punktów otrzymujemy wielomian stopnia co najwyżej 2.
- Obliczenia wykonujemy symbolicznie przy użyciu biblioteki SymPy.
"""

import sympy as sp


def main():
    # Zmienna symboliczna
    x = sp.symbols('x')

    # Punkty interpolacji
    points = [(1, 5), (2, 7), (3, 6)]

    print("\n--- Zadanie 10: interpolacja wielomianem Lagrange'a ---")
    print("Punkty interpolacji:", points)

    # Wyznaczenie wielomianu interpolacyjnego
    P = sp.interpolate(points, x)

    print("\nWielomian interpolujący:")
    print(P)

    print("\nPostać rozwinięta:")
    print(sp.expand(P))


if __name__ == '__main__':
    main()
