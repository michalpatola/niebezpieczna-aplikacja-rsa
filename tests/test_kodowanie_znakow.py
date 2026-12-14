'''
plik testowy sprawdzajacy kodowanie znakow
'''

#Żeby działało odwoływanie do plków spoza obecnego katalogu
import sys
from pathlib import Path
katalog_nadrzedny = Path(__file__).resolve().parent.parent
sys.path.append(str(katalog_nadrzedny))

from rsa.kodowanie_znakow import (
    _dec_na_bin,
    _dopelnij_do_bajtu,
    _znajdz_indeks,
    _zakoduj_znak,
    _DOPUSZCZONE_ZNAKI,
)


def zglasza_wyjatek(funkcja) -> bool:
    try:
        funkcja()
    except Exception:
        return True
    return False



def test__dec_na_bin_znane_wartosci():
    assert _dec_na_bin(0) == "0"
    assert _dec_na_bin(1) == "1"
    assert _dec_na_bin(5) == "101"
    assert _dec_na_bin(8) == "1000"
    assert _dec_na_bin(255) == "11111111"


def test__dec_na_bin_zgodne_z_pythonem():
    for liczba in range(0, 300):
        assert _dec_na_bin(liczba) == bin(liczba)[2:]   


def test__dopelnij_do_bajtu_dodaje_zera():
    assert _dopelnij_do_bajtu("101") == "00000101"
    assert _dopelnij_do_bajtu("1") == "00000001"
    assert _dopelnij_do_bajtu("1000") == "00001000"


def test__dopelnij_do_bajtu_pelny_bajt_bez_zmian():
    assert _dopelnij_do_bajtu("10110011") == "10110011"


# --- _znajdz_indeks ---

def test__znajdz_indeks():
    assert _znajdz_indeks(" ", _DOPUSZCZONE_ZNAKI) == 0
    assert _znajdz_indeks("0", _DOPUSZCZONE_ZNAKI) == 1
    assert _znajdz_indeks("a", _DOPUSZCZONE_ZNAKI) == 11
    assert _znajdz_indeks("€", _DOPUSZCZONE_ZNAKI) == -1 


# --- _zakoduj_znak ---

def test__zakoduj_znak_zawsze_osiem_bitow():
    for znak in _DOPUSZCZONE_ZNAKI:
        kod = _zakoduj_znak(znak)
        assert len(kod) == 8
        assert all(bit in "01" for bit in kod)


def test__zakoduj_znak_znane_wartosci():
    assert _zakoduj_znak(" ") == "00000000"   
    assert _zakoduj_znak("0") == "00000001"   
    assert _zakoduj_znak("a") == "00001011"   


def test__zakoduj_znak_odrzuca_bledne_dane():
    assert zglasza_wyjatek(lambda: _zakoduj_znak("€"))    
    assert zglasza_wyjatek(lambda: _zakoduj_znak("ab"))   
    assert zglasza_wyjatek(lambda: _zakoduj_znak(""))    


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
