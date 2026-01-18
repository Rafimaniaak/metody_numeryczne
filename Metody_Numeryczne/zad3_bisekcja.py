# Funkcja, której pierwiastek chcemy znaleźć
def f(x):
    return x**3 + x - 1  # równanie: x³ + x - 1 = 0

# Implementacja metody bisekcji
def bisekcja(a, b, E):
    # Sprawdzenie, czy funkcja zmienia znak w przedziale [a, b]
    if f(a) * f(b) >= 0:
        print("Brak zmiany znaku – metoda bisekcji nie może być zastosowana.")
        return None

    # Główna pętla – wykonujemy, aż przedział będzie mniejszy niż dokładność E
    while (b - a) / 2 > E:
        c = (a + b) / 2  # punkt środkowy
        if f(c) == 0:    # jeśli trafimy dokładnie w pierwiastek
            return c
        elif f(a) * f(c) < 0:
            b = c  # pierwiastek jest w lewej połowie
        else:
            a = c  # pierwiastek jest w prawej połowie

    # Zwracamy środek przedziału jako przybliżony pierwiastek
    return (a + b) / 2

# Dane wejściowe
a, b, E = 0, 1, 0.01

# Wywołanie metody
pierwiastek = bisekcja(a, b, E)

# Wynik
print(f"Pierwiastek równania x^3 + x - 1 = 0 w przedziale [0,1]: {pierwiastek:.4f}")