# Funkcja obliczająca wartość wielomianu w punkcie metodą Hornera
def horner_wartosc(wsp, x):
    # wsp – lista współczynników wielomianu od najwyższej potęgi
    # x – punkt, w którym obliczamy wartość
    wynik = wsp[0]  # zaczynamy od pierwszego współczynnika
    for a in wsp[1:]:  # przechodzimy przez resztę współczynników
        wynik = wynik * x + a  # schemat Hornera
    return wynik

# Przykładowy wielomian: W(x) = 2x³ - 3x² + 5x - 7
wspolczynniki = [2, -3, 5, -7]
x0 = 3  # punkt, w którym obliczamy wartość

# Wywołanie funkcji i wynik
print(f"W({x0}) = {horner_wartosc(wspolczynniki, x0)}")