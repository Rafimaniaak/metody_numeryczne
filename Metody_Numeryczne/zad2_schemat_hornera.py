# Funkcja realizująca dzielenie wielomianu przez dwumian (x - c)
def horner_dzielenie(wsp, c):
    # wsp – współczynniki wielomianu od najwyższej potęgi
    # c – wartość z dwumianu (x - c)

    n = len(wsp)  # liczba współczynników
    b = [wsp[0]]  # pierwszy współczynnik przenosimy bez zmian

    # Dla każdego kolejnego współczynnika stosujemy schemat Hornera
    for i in range(1, n):
        b.append(wsp[i] + b[i - 1] * c)

    reszta = b.pop()  # ostatni element to reszta z dzielenia
    return b, reszta  # zwracamy iloraz i resztę


# Przykładowy wielomian: W(x) = 2x³ - 3x² + 5x - 7
# Dzielimy przez (x - 2)
wspolczynniki = [2, -3, 5, -7]
c = 2

# Wywołanie funkcji
iloraz, reszta = horner_dzielenie(wspolczynniki, c)

# Wyniki
print("Iloraz wielomianu:", iloraz)
print("Reszta:", reszta)