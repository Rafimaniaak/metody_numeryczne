#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zadanie 9 — reguła Simpsona (metoda parabol) z objaśnieniami
Zadanie: obliczyć ∫_0^1 (sin(x) e^{-3x} + x^3) dx przy użyciu reguły Simpsona
Parametry: n = 2 (liczba podprzedziałów musi być parzysta)
Uwagi:
- Reguła Simpsona wymaga parzystej liczby podprzedziałów n.
- Dla porównania obliczamy także wartość referencyjną przy użyciu bardzo dużego n_ref.
- Obliczamy również przybliżone oszacowanie błędu używając max |f^{(4)}(x)|.
"""

import math
import numpy as np
from sympy import symbols, sin, exp, diff, lambdify

def simpson_composite(f, a, b, n):
    """Złożona reguła Simpsona (n musi być parzyste)."""
    if n % 2 != 0:
        raise ValueError("n musi być parzyste dla reguły Simpsona.")
    h = (b - a) / n
    xs = [a + i*h for i in range(n+1)]
    s = f(xs[0]) + f(xs[-1])
    for i in range(1, n):
        coef = 4 if i % 2 == 1 else 2
        s += coef * f(xs[i])
    return (h / 3.0) * s


def main():
    x = symbols('x')
    expr = sin(x)*exp(-3*x) + x**3
    f = lambdify(x, expr, 'math')

    # Czwarta pochodna symboliczna służy do oszacowania błędu Simpsona
    d4_expr = diff(expr, x, 4)
    d4f = lambdify(x, d4_expr, 'math')

    a = 0.0
    b = 1.0
    n = 2  # zadane w poleceniu

    print("\n--- Zadanie 9: reguła Simpsona ---")
    print(f"Przedział: [{a}, {b}], n = {n}")

    approx = simpson_composite(f, a, b, n)

    # Obliczmy wartość referencyjną przez bardzo drobne Simpsona (n_ref duże i parzyste)
    n_ref = 4000
    simpson_ref = simpson_composite(f, a, b, n_ref)

    # Oszacowanie błędu poprzez max |f^{(4)}(x)| obliczone numerycznie na siatce
    xs = np.linspace(a, b, 2001)
    max_f4 = max(abs(d4f(xx)) for xx in xs)
    error_bound = ((b - a)**5) / (180.0 * (n**4)) * max_f4

    print(f"Przybliżenie Simpsona (n={n}): {approx}")
    print(f"Wartość referencyjna (n_ref={n_ref}): {simpson_ref}")
    print(f"Rzeczywisty błąd (porównanie z referencją): {abs(simpson_ref - approx)}")
    print(f"Przybliżone oszacowanie błędu (na podstawie max|f^(4)|): {error_bound}")


if __name__ == '__main__':
    main()
