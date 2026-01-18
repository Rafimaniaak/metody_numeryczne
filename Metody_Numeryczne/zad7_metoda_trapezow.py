#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zadanie 7 — metoda trapezów (całkowanie numeryczne) z objaśnieniami
Zadanie: obliczyć ∫_0^1 sqrt(1+x) dx za pomocą metody trapezów
Parametry: krok h = 1/3
Uwagi i kroki obliczeń:
- Sprawdzamy, czy krok h dzieli dokładnie przedział [a,b].
- Obliczamy sumę brzegów i sumę punktów wewnętrznych według formuły złożonej metody trapezów.
- Dodatkowo liczymy analityczną całkę do porównania oraz przybliżone oszacowanie błędu
  wykorzystując maksymalną wartość |f''(x)| na przedziale (obliczoną numerycznie).
"""

import math
import numpy as np
from sympy import symbols, sqrt, diff, lambdify

def trapezoidal_composite(f, a, b, h):
    """Złożona metoda trapezów z krokiem h."""
    n_float = (b - a) / h
    if abs(n_float - round(n_float)) > 1e-12:
        raise ValueError("Krok h nie dzieli dokładnie przedziału [a,b].")
    n = int(round(n_float))

    xs = [a + i*h for i in range(n+1)]
    ys = [f(x) for x in xs]
    # Reguła trapezów (złożona)
    return h * (0.5*ys[0] + sum(ys[1:-1]) + 0.5*ys[-1])


def main():
    x = symbols('x')
    expr = sqrt(1 + x)
    f = lambdify(x, expr, 'math')

    # Druga pochodna symbolicznie (użyta do oszacowania błędu)
    d2_expr = diff(expr, x, 2)
    d2f = lambdify(x, d2_expr, 'math')

    a = 0.0
    b = 1.0
    h = 1.0 / 3.0  # zadane w poleceniu

    print("\n--- Zadanie 7: metoda trapezów ---")
    print(f"Przedział: [{a}, {b}], krok h = {h}")

    approx = trapezoidal_composite(f, a, b, h)
    # Całka analityczna ∫ sqrt(1+x) dx = (2/3) (1+x)^{3/2}
    exact = (2.0/3.0) * ((1 + b)**1.5 - (1 + a)**1.5)

    # Oszacowanie błędu: (b-a)/12 * h^2 * max |f''(x)| (przybliżone dla złożonej reguły)
    xs = np.linspace(a, b, 1001)
    max_f2 = max(abs(d2f(xx)) for xx in xs)
    error_bound = ((b - a) / 12.0) * (h**2) * max_f2

    print(f"Przybliżenie (trapezy): {approx}")
    print(f"Wartość dokładna (analitycznie): {exact}")
    print(f"Błąd bezwzględny: {abs(exact - approx)}")
    print(f"Przybliżone oszacowanie błędu: {error_bound}")


if __name__ == '__main__':
    main()
