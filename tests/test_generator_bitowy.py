'''
plik testowy do generowania n-bitowych liczb pierwszych
'''

from rng.niebezpieczny_rng import NiebezpiecznyRNG
from rsa.kodowanie_znakow import _bin_na_dec, _dec_na_bin
from rsa.rsa_male_liczby import _czy_pierwsza
from rng.miller_rabin import czy_pierwsza_miller_rabin


# pomocnik: sprawdza, czy wywołanie rzuca wyjątek
def zglasza_wyjatek(funkcja) -> bool:
    try:
        funkcja()
    except Exception:
        return True
    return False


# --- zamiana binarna -> dziesiętna ---

def test_bin_na_dec():
    assert _bin_na_dec("0") == 0
    assert _bin_na_dec("1") == 1
    assert _bin_na_dec("1011") == 11
    assert _bin_na_dec("11111111") == 255
    assert _bin_na_dec("0001011") == 11  # zera wiodące nic nie zmieniają


def test_bin_na_dec_odwrotna_do_dec_na_bin():
    for liczba in range(1000):
        assert _bin_na_dec(_dec_na_bin(liczba)) == liczba




# --- losowy bit ---

def test_losowy_bit_zwraca_zero_albo_jeden():
    rng = NiebezpiecznyRNG(42)
    for i in range(200):
        assert rng.losowy_bit() in ("0", "1")


def test_losowe_bity_nie_ida_na_zmiane():
    # najniższy bit LCG daje 1, 0, 1, 0, ... - nasz bit nie może tak wyglądać
    rng = NiebezpiecznyRNG(42)
    bity = "".join(rng.losowy_bit() for i in range(64))
    assert bity != "10" * 32
    assert bity != "01" * 32
    assert "0" in bity and "1" in bity


# --- n-bitowa liczba pierwsza ---

def test_liczba_ma_dokladnie_n_bitow_i_zaczyna_sie_od_jedynki():
    rng = NiebezpiecznyRNG(42)
    for n in range(2, 65):
        liczba = rng.losowa_liczba_pierwsza_bitowa(n)
        assert len(liczba) == n
        assert liczba[0] == "1"
        assert all(znak in "01" for znak in liczba)


def test_wygenerowana_liczba_jest_pierwsza():
    rng = NiebezpiecznyRNG(42)
    for n in range(2, 25):
        # dla małych n sprawdzamy prostym dzieleniem, niezależnie od Millera-Rabina
        assert _czy_pierwsza(_bin_na_dec(rng.losowa_liczba_pierwsza_bitowa(n)))
    for n in [32, 64, 128, 256]:
        assert czy_pierwsza_miller_rabin(_bin_na_dec(rng.losowa_liczba_pierwsza_bitowa(n)))


def test_dla_dwoch_bitow_wychodzi_2_albo_3():
    rng = NiebezpiecznyRNG(42)
    wyniki = set(rng.losowa_liczba_pierwsza_bitowa(2) for i in range(50))
    assert wyniki == {"10", "11"}


def test_trafia_w_rozne_liczby_pierwsze():
    # 5-bitowe liczby pierwsze to 17, 19, 23, 29, 31 - powinniśmy trafić we wszystkie
    rng = NiebezpiecznyRNG(42)
    wyniki = set(_bin_na_dec(rng.losowa_liczba_pierwsza_bitowa(5)) for i in range(200))
    assert wyniki == {17, 19, 23, 29, 31}


def test_to_samo_ziarno_daje_ta_sama_liczbe():
    # słabość generatora: znając ziarno (czas), da się odtworzyć liczbę pierwszą
    assert NiebezpiecznyRNG(1234).losowa_liczba_pierwsza_bitowa(64) == \
        NiebezpiecznyRNG(1234).losowa_liczba_pierwsza_bitowa(64)


def test_za_malo_bitow():
    rng = NiebezpiecznyRNG(42)
    assert zglasza_wyjatek(lambda: rng.losowa_liczba_pierwsza_bitowa(1))
    assert zglasza_wyjatek(lambda: rng.losowa_liczba_pierwsza_bitowa(0))
