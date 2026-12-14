from dzialania_binarne import (
    dodaj,
    pomnoz,
    zmien_znak_liczby,
    porownaj,
    podziel_calkowicie_przez_2,
    podziel_calkowicie_z_reszta,
    usun_zera_wiodace
)


# oblicza a^n mod m
def _szybkie_potegowanie_modulo(a: str, n: str, m: str) -> str:
    wynik = "1"
    while n != "0":
        if n[-1] == "1":
            _, wynik = podziel_calkowicie_z_reszta(pomnoz(wynik, a), m)
        _, a = podziel_calkowicie_z_reszta(pomnoz(a, a), m)
        n = podziel_calkowicie_przez_2(n)

    return wynik


# znajduje NWD(a,b)
def _prosty_algorytm_euklidesa(a: str, b: str) -> str:
    while b != "0":
        _, r = podziel_calkowicie_z_reszta(a, b)
        a = b
        b = r
    return a


# zwraca tablicę kolejnych ilorazów
def _zwroc_tablice_ilorazow(a: str, b: str) -> list[str]:
    Q = []

    # chcemy, żeby zawsze pierwsza liczba była niemniejsza od drugiej
    if porownaj(a, b) == -1:
        a, b = b, a

    # b w końcu stanie się jedynką, bo a i b są względnie pierwsze (sprawdzamy to gdzie indziej)
    while b != "1":
        q, r = podziel_calkowicie_z_reszta(a, b)
        Q.append(q)
        a = b
        b = r
    
    return Q


# zwraca x takie, że x * a + y * m = 1 (mod m), czyli oblicza a^(-1)
def _rozszerzony_algorytm_euklidesa(a: str, m: str) -> str:
    Q = _zwroc_tablice_ilorazow(a, m)
    x = zmien_znak_liczby(Q[-1])
    y = "1"

    # zauważyłem, jak współczynniki przy coraz wcześniejszych parach reszt zależą od poprzedniej pary współczynników, rozpisując sobie na przykładzie
    for i in range(len(Q) - 2, -1, -1):
        x, y = dodaj(y, zmien_znak_liczby(pomnoz(x, Q[i]))), x

    return podziel_calkowicie_z_reszta(x, m)[1] # modulo jest po to, żeby x był ze zbioru {0, 1, 2, ..., m - 1}


# # sprawdza, czy podana liczba jest liczbą pierwszą (ZBYT WOLNA DLA DUŻYCH LICZB, dlatego używamy testu millera-rabina z katalogu rng)
# def _czy_pierwsza(liczba: str) -> bool:
#     i = "10"
#     iloczyn = pomnoz(i, i)
#     while porownaj(iloczyn, liczba) <= 0:
#         if podziel_calkowicie_z_reszta(liczba, i)[1] == "0":
#             return False
#         i = dodaj(i, "1")
#         iloczyn = pomnoz(i, i)

#     return True


# znajduje klucz prywatny d, czyli odwrotność e w modulo (p-1)*(q-1)
def znajdz_klucz_prywatny(p: str, q: str, e: str) -> str:
    p = usun_zera_wiodace(p)
    q = usun_zera_wiodace(q)
    e = usun_zera_wiodace(e)

    if p == q:
        raise Exception("p oraz q muszą być różne od siebie!") # inaczej wzór na fi byłby inny ((fi = p*(p-1)) oraz złamanie N byłoby trywialne

    fi = pomnoz(dodaj(p, "-1"), dodaj(q, "-1"))

    # # pierwszość sprawdza funkcja generująca p i q:
    # if not (_czy_pierwsza(p) and _czy_pierwsza(q)):
    #     raise Exception("Zarówno p, jak i q muszą być liczbami pierwszymi!")
    if porownaj(e, "1") <= 0 or porownaj(e, fi) >= 0:
        raise Exception("e musi być większe od 1 i mniejsze od (p - 1) * (q - 1)")
    if _prosty_algorytm_euklidesa(e, fi) != "1":
        raise Exception("e musi być względnie pierwsze z (p - 1) * (q - 1)")

    d = _rozszerzony_algorytm_euklidesa(e, fi)

    if d == e:
        raise Exception("Ale pech! Klucz prywatny wyszedł taki sam jak publiczny (niedopuszczalne)! Wybierz inny klucz publiczny (wykładnik e)!")

    return d


# szyfruje blok wiadomości za pomocą RSA
def zaszyfruj_rsa(tekst_jawny: str, klucz_publiczny: str, modul_systemu: str) -> str:
    tekst_jawny = usun_zera_wiodace(tekst_jawny)
    klucz_publiczny = usun_zera_wiodace(klucz_publiczny)
    modul_systemu = usun_zera_wiodace(modul_systemu)

    if porownaj(tekst_jawny, "0") == -1 or porownaj(tekst_jawny, modul_systemu) >= 0:
        raise Exception("Wiadomość musi być większa lub równa 0 i mniejsza od modułu systemu!") # inaczej nie będzie się dało jednoznacznie odszyfrować szyfrogramu
    
    szyfrogram = _szybkie_potegowanie_modulo(tekst_jawny, klucz_publiczny, modul_systemu)

    if szyfrogram == tekst_jawny:
        raise Exception("Ale pech! Szyfrogram wyszedł taki sam jak tekst jawny (niedopuszczalne)! Wybierz inny tekst jawny (wiadomość M)!")

    return szyfrogram


# odszyfrowuje blok wiadomości za pomocą RSA
def odszyfruj_rsa(szyfrogram: str, klucz_prywatny: str, modul_systemu: str) -> str:
    return _szybkie_potegowanie_modulo(szyfrogram, klucz_prywatny, modul_systemu)
