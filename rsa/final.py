from kodowanie_znakow import (
    zakoduj_wiadomosc,
    odkoduj_wiadomosc
)
from rsa_duze_liczby import (
    zaszyfruj_rsa,
    odszyfruj_rsa
)


# szyfruje wiadomość tekstową przy użyciu RSA
# szyfrogram jest listą zaszyfrowanych bloków wiadomości
def zaszyfruj_wiadomosc(wiadomosc: str, klucz_publiczny: str, modul_systemu: str) -> list[str]:
    bloki = zakoduj_wiadomosc(wiadomosc)
    szyfrogram = []

    for blok in bloki:
        szyfrogram.append(zaszyfruj_rsa(blok, klucz_publiczny, modul_systemu))

    return szyfrogram


# odszyfrowuje wiadomość, będącą listą bloków szyfrogamu, przy użyciu RSA
def odszyfruj_wiadomosc(szyfrogram: list[str], klucz_prywatny: str, modul_systemu: str) -> str:
    tekst_jawny = []

    for blok in szyfrogram:
        tekst_jawny.append(odszyfruj_rsa(blok, klucz_prywatny, modul_systemu))

    return odkoduj_wiadomosc(tekst_jawny)
