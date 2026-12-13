#Żeby działało odwoływanie do plków spoza obecnego katalogu
import sys
from pathlib import Path
katalog_nadrzedny = Path(__file__).resolve().parent.parent
sys.path.append(str(katalog_nadrzedny))

from rng.miller_rabin import (
    rozloz_na_potege_dwojki,
    czy_pierwsza_miller_rabin
)
from rsa.rsa_male_liczby import _czy_pierwsza

def test_rozklad_na_potege_dwojki():
    # n - 1 = 2^s * d, d nieparzyste
    assert rozloz_na_potege_dwojki(13) == (2, 3)    # 12 = 2^2 * 3
    assert rozloz_na_potege_dwojki(17) == (4, 1)    # 16 = 2^4 * 1
    assert rozloz_na_potege_dwojki(561) == (4, 35)  # 560 = 2^4 * 35


def test_miller_rabin_dla_pierwszych():
    for liczba in [2, 3, 5, 7, 11, 13, 37, 41, 53, 61, 97, 7919, 65537]:
        assert czy_pierwsza_miller_rabin(liczba) is True


def test_miller_rabin_dla_zlozonych():
    for liczba in [0, 1, 4, 6, 9, 15, 100, 121, 1369, 65535]:
        assert czy_pierwsza_miller_rabin(liczba) is False


def test_miller_rabin_dla_liczb_ujemnych():
    for liczba in [-1, -2, -7, -97]:
        assert czy_pierwsza_miller_rabin(liczba) is False


def test_miller_rabin_dla_liczb_carmichaela():
    # liczby Carmichaela oszukują test Fermata, ale nie Millera-Rabina
    for liczba in [561, 1105, 1729, 2465, 2821, 6601, 8911, 41041, 825265]:
        assert czy_pierwsza_miller_rabin(liczba) is False


def test_miller_rabin_dla_silnych_pseudopierwszych():
    # 2047 = 23 * 89 oszukuje test z samą podstawą 2
    # 3215031751 = 151 * 751 * 28351 oszukuje podstawy 2, 3, 5 i 7
    for liczba in [2047, 1373653, 25326001, 3215031751, 3825123056546413051]:
        assert czy_pierwsza_miller_rabin(liczba) is False


def test_miller_rabin_dla_duzych_pierwszych():
    # liczby, przy których dzielenie próbne z _czy_pierwsza byłoby bardzo wolne
    for liczba in [2**31 - 1, 2**61 - 1, 1000000007, 999999999989]:
        assert czy_pierwsza_miller_rabin(liczba) is True


def test_miller_rabin_dla_iloczynu_duzych_pierwszych():
    # typowy moduł RSA N = p * q nie może wyjść jako pierwszy
    assert czy_pierwsza_miller_rabin((2**31 - 1) * 1000000007) is False


def test_miller_rabin_zgodny_z__czy_pierwsza():
    # porównanie z prostym testem na całym małym zakresie
    for liczba in range(-5, 20000):
        assert czy_pierwsza_miller_rabin(liczba) == _czy_pierwsza(liczba)