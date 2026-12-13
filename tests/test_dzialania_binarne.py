'''
plik testowy to dzialan binarnych
'''

#Żeby działało odwoływanie do plków spoza obecnego katalogu
import sys
from pathlib import Path
katalog_nadrzedny = Path(__file__).resolve().parent.parent
sys.path.append(str(katalog_nadrzedny))

from rsa.dzialania_binarne import (
    _usun_zera_wiodace,
    dodaj,
    _dodaj_zera_na_koncu,
    pomnoz,
)


def test__usun_zera_wiodace():
    assert _usun_zera_wiodace("00101") == "101"
    assert _usun_zera_wiodace("101") == "101"
    assert _usun_zera_wiodace("1000") == "1000"
    assert _usun_zera_wiodace("0010") == "10"



def test_dodaj_zgodne_z_arytmetyka():
    pary = [("101", "1110"), ("1", "1"), ("11", "1"), ("1010", "110"), ("0", "101")]
    for a, b in pary:
        wynik = dodaj(a, b)
        assert int(wynik, 2) == int(a, 2) + int(b, 2)


def test_dodaj_rozne_dlugosci():
    assert int(dodaj("1010", "101"), 2) == 15


def test__dodaj_zera_na_koncu():
    assert _dodaj_zera_na_koncu("11", 2) == "1100"    
    assert _dodaj_zera_na_koncu("1", 0) == "1"
    assert _dodaj_zera_na_koncu("101", 3) == "101000"


def test_pomnoz_zgodne_z_arytmetyka():
    pary = [("101", "11"), ("1010", "10"), ("111", "111"), ("0", "101"), ("1", "0")]
    for a, b in pary:
        wynik = pomnoz(a, b)
        assert int(wynik, 2) == int(a, 2) * int(b, 2)


def test_pomnoz_przez_potege_dwojki():
    assert int(pomnoz("101", "100"), 2) == 20   # 5 * 4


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
