"""
Liczby ujemne kodowane są zwyczajnie przez dodanie znaku "-" na początku liczby.
"""


# usuwa zera na początku liczby binarnej (DODATNIEJ lub UJEMNEJ)
def usun_zera_wiodace(liczba: str) -> str:
    czy_minus = False
    if liczba != "" and liczba[0] == "-":
        liczba = liczba[1:]
        czy_minus = True

    dlugosc_liczby = len(liczba)

    licznik = 0
    for i in range(dlugosc_liczby):
        if liczba[i] == "0":
            licznik += 1
        else:
            break

    liczba = liczba[licznik:]

    # nie chcemy pustych liczb
    if liczba == "":
        return "0"

    if czy_minus:
        return "-" + liczba

    return liczba


# dodaje dwie DODATNIE liczby binarne
def _dodaj_dodatnie(a: str, b: str) -> str:
    if (a != "" and a[0] == "-") or (b != "" and b[0] == "-"):
        raise Exception("Obie liczby muszą być dodatnie!")

    a = usun_zera_wiodace(a)
    b = usun_zera_wiodace(b)

    dlugosc_a = len(a)
    dlugosc_b = len(b)

    # chcemy, żeby liczba a miała nie więcej cyfr niż liczba b
    if dlugosc_b < dlugosc_a:
        a, b = b, a
        dlugosc_a, dlugosc_b = dlugosc_b, dlugosc_a

    wynik = ""
    przeniesienie = 0

    # najpierw wykorzystujemy wszystkie cyfry a
    for i in range(dlugosc_a):
        indeks_a = dlugosc_a - i - 1
        indeks_b = dlugosc_b - i - 1
        suma = int(a[indeks_a]) + int(b[indeks_b]) + przeniesienie
        wynik = str(suma % 2) + wynik
        przeniesienie = suma // 2

    # potem pozostałe cyfry b
    for i in range(dlugosc_b - dlugosc_a - 1, -1, -1):
        suma = int(b[i]) + przeniesienie
        wynik = str(suma % 2) + wynik
        przeniesienie = suma // 2

    # dodajemy pozostałe przeniesienie
    wynik = str(przeniesienie) + wynik

    return usun_zera_wiodace(wynik)


# mnoży dwie DOWOLNE (zarówno dodatnie, jak i ujemne) liczby binarne w czasie O(n^2)
def pomnoz(a: str, b: str) -> str:
    a = usun_zera_wiodace(a)
    b = usun_zera_wiodace(b)

    czy_minus = False

    if a[0] == "-":
        czy_minus = not czy_minus
        a = a[1:]

    if b[0] == "-":
        czy_minus = not czy_minus
        b = b[1:]

    dlugosc_a = len(a)
    dlugosc_b = len(b)
    
    if dlugosc_b < dlugosc_a:
        a, b = b, a
        dlugosc_a, dlugosc_b = dlugosc_b, dlugosc_a

    wynik = ""

    for i in range(dlugosc_a - 1, -1, -1):
        if a[i] == "1":
            wynik = _dodaj_dodatnie(wynik, b)
        b += "0"

    if wynik == "":
        return "0"

    if czy_minus:
        return "-" + wynik

    return wynik


# działa tylko dla binarnych liczb DODATNICH: a, b
# zwraca:
# 1 - jeśli a > b
# 0 - jeśli a == b
# -1 - jeśli a < b
def porownaj(a: str, b: str) -> int:
    if (a != "" and a[0] == "-") or (b != "" and b[0] == "-"):
        raise Exception("Obie liczby muszą być dodatnie!")

    a = usun_zera_wiodace(a)
    b = usun_zera_wiodace(b)
    dlugosc_a = len(a)
    dlugosc_b = len(b)

    if dlugosc_a > dlugosc_b:
        return 1

    if dlugosc_a < dlugosc_b:
        return -1
    
    for i in range(dlugosc_a):
        if a[i] == b[i]:
            continue
        if a[i] > b[i]:
            return 1
        else:
            return -1

    return 0


# zamienia liczbę binarną ze stringa na listę (dotyczy liczb DODATNICH)
def _zamien_na_liste(liczba: str) -> list:
    if liczba != "" and liczba[0] == "-":
        raise Exception("Liczba musi być dodatnia!")

    wynik = []
    for cyfra in liczba:
        wynik.append(cyfra)

    return wynik


# oblicza a - b, gdzie a oraz b to DODATNIE liczby binarne
def _odejmij_dodatnie(a: str, b: str) -> str:
    if (a != "" and a[0] == "-") or (b != "" and b[0] == "-"):
        raise Exception("Obie liczby muszą być dodatnie!")

    a = usun_zera_wiodace(a)
    b = usun_zera_wiodace(b)

    czy_minus = False

    # jeśli wynik odejmowania miałby wyjść ujemny, to zamieniamy liczby i dodajemy minus na końcu (bo a - b = - (b - a))
    if porownaj(a, b) == -1:
        czy_minus = True
        a, b = b, a

    # zamieniam na listę, żeby dało się modyfikować poszczególne cyfry liczby binarnej
    a = _zamien_na_liste(a)
    b = _zamien_na_liste(b)

    dlugosc_a = len(a)
    dlugosc_b = len(b)

    wynik = ""

    i = 0
    # najpierw wykorzystujemy wszystkie cyfry b
    while i < dlugosc_b:
        indeks_a = dlugosc_a - i - 1
        indeks_b = dlugosc_b - i - 1
        cyfra_a = a[indeks_a]
        cyfra_b = b[indeks_b]

        if cyfra_a >= cyfra_b: # nic nie trzeba "pożyczać"
            wynik = str(int(cyfra_a) - int(cyfra_b)) + wynik
            i += 1
        else: # tutaj jest mechanizm "pożyczki"
            indeks_a = dlugosc_a - i - 2

            while a[indeks_a] != "1": # szukamy najwcześniejszej jedynki po lewej, z której będziemy pożyczać
                indeks_a -= 1

            a[indeks_a] = "0" # pożyczamy

            # zwiększamy o 1 każde zero (poza ostatnim, czyli tym, dla którego potrzebna była pożyczka) na prawo od znalezionej jedynki
            while indeks_a < dlugosc_a - i - 1:
                indeks_a += 1
                a[indeks_a] = "1"

            a[indeks_a] = "2" # ostatnie zero zwiększamy o 2

    # potem pozostałe cyfry a
    for i in range(dlugosc_a - dlugosc_b - 1, -1, -1):
        wynik = a[i] + wynik

    wynik = usun_zera_wiodace(wynik)

    if czy_minus:
        return "-" + wynik

    return wynik


# zwraca (-1) * liczba dla DOWOLNEJ liczby binarnej
def zmien_znak_liczby(liczba: str) -> str:
    if liczba[0] == "-":
        return liczba[1:]
    return "-" + liczba


# dodaje dwie DOWOLNE (zarówno dodatnie, jak i ujemne) liczby binarne
def dodaj(a: str, b: str) -> str:
    if a == "":
        return usun_zera_wiodace(b)
    
    if b == "":
        return usun_zera_wiodace(a)
    
    if a[0] != "-" and b[0] != "-":
        return _dodaj_dodatnie(a, b)
    
    if a[0] == "-" and b[0] == "-":
        return "-" + _dodaj_dodatnie(zmien_znak_liczby(a), zmien_znak_liczby(b))

    if a[0] != "-" and b[0] == "-":
        return _odejmij_dodatnie(a, zmien_znak_liczby(b))

    if a[0] == "-" and b[0] != "-":
        return _odejmij_dodatnie(b, zmien_znak_liczby(a))


# oblicza wynik z dzielenia całkowitego liczba przez 2 dla DOWOLNEJ liczby binarnej
def podziel_calkowicie_przez_2(liczba: str) -> str:
    liczba = usun_zera_wiodace(liczba)

    if liczba == "0" or liczba == "1":
        return "0"

    if liczba == "-1":
        return "-1"

    dlugosc_liczby = len(liczba)
    liczba = liczba[:(dlugosc_liczby - 1)]

    if liczba[0] == "-":
        return dodaj(liczba, "-1")

    return liczba


# oblicza wynik z dzielenia całkowitego a przez b dla DOWOLNYCH liczb binarnych
# działa zgodnie z zasadami matematyki
# w szczególności podziel_calkowicie_z_reszta(a, b) nie musi się równać podziel_calkowicie_z_reszta(-a, -b)
# ORAZ
# oblicza resztę z dzielenia a przez b dla DOWOLNYCH liczb binarnych
# działa zgodnie z zasadami matematyki (reszta z dzielenia jest zawsze nieujemna), czyli tak:
# a mod b = a - b * (a // b)
def podziel_calkowicie_z_reszta(a: str, b: str) -> str:
    a = usun_zera_wiodace(a)
    b = usun_zera_wiodace(b)

    czy_jeden = False # mówi, czy trzeba dodać jeden do wyniku przed ewentualnym dodaniem minusa (podłoga z dzielenia dodatniej liczby to jak sufit po usunięciu jej minusa)
    czy_minus = False # mówi, czy trzeba na końcu dodać minus do wyniku

    if a[0] == "-":
        czy_minus = not czy_minus
        czy_jeden = True
        a = a[1:]

    if b[0] == "-":
        czy_minus = not czy_minus
        b = b[1:]

    if b == "0":
        raise Exception("Nie można dzielić przez zero!")

    # jeśli dzielna jest mniejsza od dzielnika, to od razu można podać wynik
    if porownaj(a, b) == -1:
        if czy_jeden:
            if czy_minus:
                return "-1", dodaj(b, zmien_znak_liczby(a))
            return "1", dodaj(b, zmien_znak_liczby(a))
        return "0", a

    # zrezygnowałem z wyszukiwania binarnego wyniku i zastosowałem schemat znany z dzielenia w słupku
    # zbiło to złożoność dzielenia (oraz przede wszystkim modulo!) z O(n^3) na O(n^2)
    dlugosc_a = len(a)
    dlugosc_b = len(b)
    wycinek_a = a[:dlugosc_b]
    if porownaj(wycinek_a, b) >= 0:
        wynik = "1" 
        reszta = _odejmij_dodatnie(wycinek_a, b)
    else:
        wynik = "0"
        reszta = wycinek_a

    indeks_a = dlugosc_b
    while indeks_a < dlugosc_a:
        reszta += a[indeks_a]
        if porownaj(reszta, b) >= 0:
            wynik += "1"
            reszta = _odejmij_dodatnie(reszta, b)
        else:
            wynik += "0"

        indeks_a += 1

    # ostateczne modyfikacje wyniku
    if czy_jeden:
        wynik = _dodaj_dodatnie(wynik, "1")
        reszta = _dodaj_dodatnie(reszta, "1")
    if czy_minus:
        wynik = "-" + wynik

    return usun_zera_wiodace(wynik), usun_zera_wiodace(reszta)


# przesunięcie bitowe liczby a o n pozycji w lewo
def przesun_w_lewo(a: str, n: str) -> str:
    return a + n * "0"


# zwraca (len(a) - n) pierwszych i n ostatnich cyfr liczby binarnej
def podziel_na_czesci(a: str, n: str) -> str:
    dlugosc_a = len(a)
    indeks_konca = dlugosc_a - n

    if indeks_konca <= 0:
        return "0", a

    return a[:indeks_konca], a[indeks_konca:]


# funkcja rekurencyjna dla poniższej funkcji pomnoz_karatsuby
# zwraca wynik mnożenia dwóch dodatnich liczb a i b
# dlugosc_odciecia to dlugosc liczby, poniżej której przechodzimy na zwykłe mnożenie (przyspieszenie ze względu na narzut rekurencji)
# wartość dlugosc_odciecia = 24 została wyznaczona eksperymentalnie (a przynajmniej na razie jest najlepsza)
def rekurencja_karatsuby(a: str, b: str) -> str:
    dlugosc_a = len(a)
    dlugosc_b = len(b)
    n = max(dlugosc_a, dlugosc_b)
    m = n // 2

    lewa_polowa_a, prawa_polowa_a = podziel_na_czesci(a, m)
    lewa_polowa_b, prawa_polowa_b = podziel_na_czesci(b, m)

    dlugosc_odciecia = 24
    if len(lewa_polowa_a) <= dlugosc_odciecia or len(prawa_polowa_a) <= dlugosc_odciecia or len(lewa_polowa_b) <= dlugosc_odciecia or len(prawa_polowa_b) <= dlugosc_odciecia:
        return pomnoz(a, b)

    z_2 = rekurencja_karatsuby(lewa_polowa_a, lewa_polowa_b)
    z_0 = rekurencja_karatsuby(prawa_polowa_a, prawa_polowa_b)
    p = rekurencja_karatsuby(_dodaj_dodatnie(lewa_polowa_a, prawa_polowa_a), _dodaj_dodatnie(lewa_polowa_b, prawa_polowa_b))
    z_1 = _odejmij_dodatnie(_odejmij_dodatnie(p, z_2), z_0)

    pierwszy = przesun_w_lewo(z_2, 2 * m)
    drugi = przesun_w_lewo(z_1, m)
    trzeci = z_0

    return _dodaj_dodatnie(_dodaj_dodatnie(pierwszy, drugi), trzeci)


# mnoży dwie DOWOLNE (zarówno dodatnie, jak i ujemne) liczby binarne w czasie O(n^(log2(3)))
# obecnie jest tylko trochę szybsza od funkcji pomnoz, ale po przepisaniu do C++ różnica może być większa
def pomnoz_karatsuby(a: str, b: str) -> str:
    a = usun_zera_wiodace(a)
    b = usun_zera_wiodace(b)

    czy_minus = False

    if a[0] == "-":
        czy_minus = not czy_minus
        a = a[1:]

    if b[0] == "-":
        czy_minus = not czy_minus
        b = b[1:]

    wynik = rekurencja_karatsuby(a, b)

    if wynik == "":
        return "0"

    if czy_minus:
        return "-" + wynik

    return wynik
