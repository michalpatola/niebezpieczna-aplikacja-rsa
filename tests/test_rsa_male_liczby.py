'''
plik testowy do rsa
'''

#Żeby działało odwoływanie do plków spoza obecnego katalogu
import sys
from pathlib import Path
katalog_nadrzedny = Path(__file__).resolve().parent.parent
sys.path.append(str(katalog_nadrzedny))

from rsa.rsa_male_liczby import (
    _szybkie_potegowanie_modulo,
    _prosty_algorytm_euklidesa,
    _rozszerzony_algorytm_euklidesa,
    _czy_pierwsza,
    _znajdz_klucz_prywatny,
    _zaszyfruj_rsa,
    _odszyfruj_rsa,
)


# pomocnik: sprawdza, czy wywołanie rzuca wyjątek
def zglasza_wyjatek(funkcja) -> bool:
    try:
        funkcja()
    except Exception:
        return True
    return False


# --- potęgowanie modularne ---

def test_potegowanie_zgodne_z_wbudowanym_pow():
    przypadki = [(2, 10, 1000), (7, 0, 13), (5, 117, 19), (123, 456, 789), (3, 3, 7)]
    for a, n, m in przypadki:
        assert _szybkie_potegowanie_modulo(a, n, m) == pow(a, n, m)


def test_potegowanie_wykladnik_zero():
    # a^0 = 1 (mod m)
    assert _szybkie_potegowanie_modulo(999, 0, 17) == 1


# --- NWD ---

def test_nwd_znane_wartosci():
    assert _prosty_algorytm_euklidesa(12, 8) == 4
    assert _prosty_algorytm_euklidesa(17, 5) == 1   # względnie pierwsze
    assert _prosty_algorytm_euklidesa(100, 75) == 25


# --- test pierwszości ---

def test__czy_pierwsza_dla_pierwszych():
    for liczba in [2, 3, 5, 7, 11, 13, 61, 53, 97]:
        assert _czy_pierwsza(liczba) is True


def test__czy_pierwsza_dla_zlozonych():
    for liczba in [0, 1, 4, 6, 9, 15, 100, 121]:
        assert _czy_pierwsza(liczba) is False


# --- odwrotność modularna ---

def test_odwrotnosc_modularna():
    # (a * a^-1) mod m powinno dać 1
    przypadki = [(3, 7), (5, 12), (7, 160), (17, 3120)]
    for a, m in przypadki:
        odwrotnosc = _rozszerzony_algorytm_euklidesa(a, m)
        assert (a * odwrotnosc) % m == 1


# --- klucz prywatny ---

def test_klucz_prywatny_znane_przyklady():
    # klasyczny przykład podręcznikowy
    assert _znajdz_klucz_prywatny(61, 53, 17) == 2753
    assert _znajdz_klucz_prywatny(17, 11, 7) == 23


def test_klucz_prywatny_odrzuca_bledne_dane():
    assert zglasza_wyjatek(lambda: _znajdz_klucz_prywatny(7, 7, 5))      # p == q
    assert zglasza_wyjatek(lambda: _znajdz_klucz_prywatny(8, 11, 7))     # p nie jest pierwsze
    assert zglasza_wyjatek(lambda: _znajdz_klucz_prywatny(17, 11, 1))    # e za małe
    assert zglasza_wyjatek(lambda: _znajdz_klucz_prywatny(17, 11, 5))    # NWD(e, fi) != 1 (fi=160)


# --- pełny obieg: szyfrowanie -> odszyfrowanie ---

def test_round_trip_odszyfrowanie_zwraca_oryginal():
    p, q, e = 17, 11, 7
    N = p * q
    d = _znajdz_klucz_prywatny(p, q, e)
    for M in [2, 3, 10, 100, 185]:        # wszystkie względnie pierwsze z N = 187        # wszystkie względnie pierwsze z N = 187
        szyfrogram = _zaszyfruj_rsa(M, e, N)
        assert _odszyfruj_rsa(szyfrogram, d, N) == M


def test_round_trip_wiekszy_klucz():
    p, q, e = 61, 53, 17
    N = p * q
    d = _znajdz_klucz_prywatny(p, q, e)
    for M in [2, 42, 1000, 3000]:
        szyfrogram = _zaszyfruj_rsa(M, e, N)
        assert _odszyfruj_rsa(szyfrogram, d, N) == M


def test_szyfrowanie_odrzuca_bledne_dane():
    N, e = 187, 7
    assert zglasza_wyjatek(lambda: _zaszyfruj_rsa(187, e, N))   # M >= N
    assert zglasza_wyjatek(lambda: _zaszyfruj_rsa(-1, e, N))    # M < 0
    assert zglasza_wyjatek(lambda: _zaszyfruj_rsa(11, e, N))    # NWD(M, N) != 1 (11 | 187)


# --- prosty runner, gdy uruchamiamy bez pytesta ---

if __name__ == "__main__":
    testy = [f for nazwa, f in sorted(globals().items())
             if nazwa.startswith("test_") and callable(f)]
    bledy = 0
    for test in testy:
        try:
            test()
            print("[OK]   " + test.__name__)
        except AssertionError as e:
            bledy += 1
            print("[BLAD] " + test.__name__ + ": " + str(e))
    print("\n{}/{} testow przeszlo".format(len(testy) - bledy, len(testy)))
    sys.exit(1 if bledy else 0)
