# napis zawierający wszystkie znaki obsługiwane przez nasz komunikator
_DOPUSZCZONE_ZNAKI = r""" 0123456789aąbcćdeęfghijklłmnńoópqrsśtuvwxyzźżAĄBCĆDEĘFGHIJKLŁMNŃOÓPQRSŚTUVWXYZŹŻ`~!@#$%^&*()-_=+[]{}\|;:'",.<>/?"""


# konwertuje liczbę dziesiętną na binarną
def _dec_na_bin(liczba: int) -> str:
    wynik = ""

    if liczba == 0:
          wynik = "0"

    while liczba > 0:
          wynik = str(liczba % 2) + wynik
          liczba //= 2

    return wynik


# konwertuje liczbę binarną na dziesiętną
def _bin_na_dec(liczba: str) -> int:
    wynik = 0
    obecna_potega_2 = 1
    for i in range(len(liczba) - 1, -1, -1):
        if liczba[i] == "1":
            wynik = wynik + obecna_potega_2

        obecna_potega_2 *= 2

    return wynik


# dopelnia ciąg znaków reprezentujący liczbę binarną do 8 bitów
def _dopelnij_do_bajtu(liczba: str) -> str:
    while len(liczba) < 8:
        liczba = "0" + liczba
    return liczba


# znajduje indeks znaku w napisie
def _znajdz_indeks(znak: chr, napis: str) -> int:
    for i in range(len(napis)):
        if napis[i] == znak:
            return i
    return -1


# zamienia znak na ciąg 8 bitów (1 bajt)
def _zakoduj_znak(znak: chr) -> str:
    if len(znak) != 1:
        raise Exception("Kodować można tylko pojedyncze znaki!")
    
    indeks = _znajdz_indeks(znak, _DOPUSZCZONE_ZNAKI)
    if indeks == -1:
         raise Exception("Kodowany znak musi być na dozwolonej liście!")
    # dopuszczone znaki są kodowane w podanej kolejności od zera
    # wystarczyłoby 7 bitów, ale zapasowo wszystkie kody będą ośmiobitowe
    return _dopelnij_do_bajtu(_dec_na_bin(indeks + 1)) # +1, żeby nie było kodu znaku składającego się z samych zer


# sprawdza, czy ciąg znaków składa się z samych zer i jedynek
def _czy_liczba_binarna(liczba: str) -> bool:
    for znak in liczba:
        if znak != "0" and znak != "1":
            return False

    return True


# zamienia ciąg bitów na odpowiadający mu znak
def _odkoduj_znak(bity: str) -> chr:
    if not _czy_liczba_binarna(bity):
        raise Exception("Nie można odkodować ciągu znaków innego niż binarnego!")

    indeks = _bin_na_dec(bity) - 1 # -1, bo w funkcji _zakoduj_znak było +1

    if indeks >= len(_DOPUSZCZONE_ZNAKI):
        raise Exception("Brak znaku o podanym ciągu bitów na dozwolonej liście!")

    return _DOPUSZCZONE_ZNAKI[indeks]


# koduje tekst jawny zgodnie z poniższymi zasadami:
# 1. tekst jawny będzie dzielony na bloki ośmioznakowe (czyli 64-bitowe) w celu szyfrowania
# 2. zakodowany blok składa się ze sklejonych zakodowanych kolejnych znaków wiadomości
# 3. zakodowana wiadomość jest listą, której elementami są kolejne bloki (ostatni może być niepełny, ale to nie szkodzi)
def zakoduj_wiadomosc(wiadomosc: str) -> list[str]:
    zakodowana = []
    dlugosc_wiadomosci = len(wiadomosc)
    blok = ""

    i = 0
    while i < dlugosc_wiadomosci:
        blok += _zakoduj_znak(wiadomosc[i])
        i += 1

        if i % 8 == 0:
            zakodowana.append(blok)
            blok = ""

    if blok != "":
        zakodowana.append(blok)

    return zakodowana


# odkodowuje odszyfrowaną wiadomość
# trzeba mieć na uwadze, że liczba zer wiodących w blokach może być mniejsza niż przed szyfrowaniem i odszyfrowywaniem
# każdy blok koduje 8 znaków (poza ostatnim, który może być krótszy)
def odkoduj_wiadomosc(wiadomosc: list[str]) -> str:
    odkodowana = ""
    liczba_blokow = len(wiadomosc)

    for i in range(liczba_blokow):
        blok = wiadomosc[i]
        dlugosc_bloku = len(blok)
        reszta = dlugosc_bloku % 8

        # sufit z (dlugosc_bloku // 8):
        if dlugosc_bloku % 8 == 0:
            liczba_znakow = dlugosc_bloku // 8
        else:
            liczba_znakow = dlugosc_bloku // 8 + 1

        mnoznik = 0
        for j in range(liczba_znakow):
            if j == 0 and reszta != 0:
                odkodowana += _odkoduj_znak(blok[:reszta])
            else:
                indeks_poczatku = reszta + mnoznik * 8
                odkodowana += _odkoduj_znak(blok[indeks_poczatku:(indeks_poczatku + 8)])
                mnoznik += 1

    return odkodowana
