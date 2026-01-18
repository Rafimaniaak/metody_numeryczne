#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zadanie 12 — metoda eliminacji Gaussa oraz rozkład LU

Zadanie:
Rozwiązać układ równań liniowych Ax = b, gdzie:

A = | 3  0  6 |
    | 1  2  8 |
    | 4  5 -2 |

b = | -12 |
    | -12 |
    |  39 |

Uwagi:
- Rozwiązanie wyznaczamy dwiema metodami:
  1) eliminacja Gaussa-Jordana,
  2) rozkład LU.
- Obliczenia wykonujemy symbolicznie w bibliotece SymPy.
"""

import sympy as sp


def main():
    # Definicja macierzy A i wektora b
    A = sp.Matrix([
        [3, 0, 6],
        [1, 2, 8],
        [4, 5, -2]
    ])

    b = sp.Matrix([-12, -12, 39])

    print("\n--- Zadanie 12: eliminacja Gaussa i rozkład LU ---")
    print("\nMacierz A:")
    print(A)

    print("\nWektor b:")
    print(b)

    # --- Metoda eliminacji Gaussa-Jordana ---
    solution_gauss = A.gauss_jordan_solve(b)

    print("\nRozwiązanie układu (Gauss-Jordan):")
    print(solution_gauss)

    # --- Rozkład LU ---
    L, U, _ = A.LUdecomposition()

    print("\nMacierz L:")
    print(L)

    print("\nMacierz U:")
    print(U)

    solution_lu = A.LUsolve(b)

    print("\nRozwiązanie układu (LU):")
    print(solution_lu)


if __name__ == '__main__':
    main()
