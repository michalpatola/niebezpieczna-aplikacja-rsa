#Żeby działało odwoływanie do plków spoza obecnego katalogu
import sys
from pathlib import Path
katalog_nadrzedny = Path(__file__).resolve().parent.parent
sys.path.append(str(katalog_nadrzedny))

from rsa.kod_python.rsa_male_liczby import _szybkie_potegowanie_modulo

# podstawy swiadkow, im wiecej sprawdzimy tym lepiej, tutaj bierzemy pierwsze 12 liczb pierwszych
PODSTAWY_MILLERA_RABINA = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]

#zapisujemy n-1 jako 2^s * d, gdzie d jest nieparzyste, zwracamy (s,d)
def rozloz_na_potege_dwojki(n):
    d = n-1
    s=0
    while d%2 == 0:
        d//=2
        s+=1
    return s,d

# sprawdzamy czy a jest swiadkiem zloznosci liczby n ( w sensie czy liczba n nie jest pierwsza )
def czy_swiadek_zloznosci(a, n, s, d):
    x=_szybkie_potegowanie_modulo(a,d,n)

    #a^d=1 albo a^d=-1 (mod n) znaczy, ze a nie jest swiadkiem
    if x==1 or x==n-1:
        return False

    # podnosimy do kwadratu s-1 razy
    for i in range(s-1):
        x=(x*x)%n
        if x==n-1:
            return False

    return True

#test millera-rabina: sprawdza czy podana liczba jest liczba pierwsza
def czy_pierwsza_miller_rabin(liczba: int) -> bool:
    if liczba < 2:
        return False

    for p in PODSTAWY_MILLERA_RABINA:
        if liczba == p:
            return True
        if liczba % p == 0:
            return False

    s, d = rozloz_na_potege_dwojki(liczba)

    for a in PODSTAWY_MILLERA_RABINA:
        if czy_swiadek_zloznosci(a, liczba, s, d):
            return False

    return True