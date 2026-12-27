"""
Do działania aplikacji wystarczą tylko te 3 poniższe funkcje.
Wszystkie pozostałe z katalogu rsa/kod_python są tylko pomocnicze.
"""


import sys
from pathlib import Path
katalog_nadrzedny = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(katalog_nadrzedny))
from rng.niebezpieczny_rng import NiebezpiecznyRNG

from time import sleep




from kodowanie_znakow import (
    zakoduj_wiadomosc,
    odkoduj_wiadomosc,
)
from dzialania_binarne import (
    usun_zera_wiodace,
    pomnoz,
    dodaj,
    porownaj,
)
from rsa_duze_liczby import (
    zaszyfruj_rsa,
    odszyfruj_rsa,
    _prosty_algorytm_euklidesa,
    _rozszerzony_algorytm_euklidesa,
)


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


# szyfruje wiadomość tekstową przy użyciu RSA
# każdy blok tekstu jawnego po zaszyfrowaniu jest dopełniany zerami wiodącymi do długości modułu systemu
# szyfrogram powstaje ze sklejenia tych dopełnionych po zaszyfrowaniu bloków, bo najłatwiej będzie przesłać ciąg znaków
def zaszyfruj_wiadomosc(wiadomosc: str, klucz_publiczny: str, modul_systemu: str) -> str:
    bloki = zakoduj_wiadomosc(wiadomosc)
    szyfrogram = ""

    for blok in bloki:
        zaszyfrowany_blok = zaszyfruj_rsa(blok, klucz_publiczny, modul_systemu)
        ile_zer = len(modul_systemu) - len(zaszyfrowany_blok)
        if ile_zer > 0:
            zaszyfrowany_blok = ile_zer * "0" + zaszyfrowany_blok
        szyfrogram += zaszyfrowany_blok

    return szyfrogram


# odszyfrowuje wiadomość, będącą ciągiem binarnym, przy użyciu RSA
def odszyfruj_wiadomosc(szyfrogram: str, klucz_prywatny: str, modul_systemu: str) -> str:
    dlugosc_modulu_systemu = len(modul_systemu)
    tekst_jawny = []
    blok = ""

    i = 0
    while i < len(szyfrogram):
        blok += szyfrogram[i]
        i += 1
        if i % dlugosc_modulu_systemu == 0:
            tekst_jawny.append(odszyfruj_rsa(blok, klucz_prywatny, modul_systemu))
            blok = ""

    return odkoduj_wiadomosc(tekst_jawny)


generator = NiebezpiecznyRNG()
liczba_bitow_modulu = 128
p = generator.losowa_liczba_pierwsza_bitowa(liczba_bitow_modulu // 2)
sleep(1)
q = generator.losowa_liczba_pierwsza_bitowa(liczba_bitow_modulu // 2)

N = pomnoz(p, q)

e = "10000000000000001"
d = znajdz_klucz_prywatny(p, q, e)

M = "Ala ma kota. Siema! Co tam słychać?"
C = zaszyfruj_wiadomosc(M, e, N)

print("C: " + C)
print("M: " + odszyfruj_wiadomosc(C, d, N))