'''
Plik odpowiadający za generator liczb pierwszych.
W implementacji został wykorzystany LCG (Linear Congruential Generator),
który kryptograficznie nie jest bezpieczny.
Generator wykorzystuje wzór x_{x+1} = (a*x_n + c) mod m,
istotą słabości tego generatora, jest wybór słabego ziarna x_0.
'''

#Żeby działało odwoływanie do plków spoza obecnego katalogu
import sys
from pathlib import Path
katalog_nadrzedny = Path(__file__).resolve().parent.parent
sys.path.append(str(katalog_nadrzedny))

from rsa.kod_python.rsa_male_liczby import _czy_pierwsza
from rng.miller_rabin import czy_pierwsza_miller_rabin
from rsa.kod_python.kodowanie_znakow import _bin_na_dec
import time

#Stałe LCG
A = 1664525
C = 1013904223
M = 2**32

class NiebezpiecznyRNG:
    def __init__(self, ziarno: int=None):
        if ziarno is None:
            ziarno = int(time.time()) #Słabość generatora - czas z dokładnością do sekundy
        self.stan = ziarno % M

    def nastepna(self) -> int:
        self.stan = (A*self.stan + C) % M
        return self.stan

    def z_zakresu(self, dolny: int, gorny: int) -> int:
        return dolny + self.nastepna()%(gorny-dolny)

    def losowa_liczba_pierwsza(self, dolny: int, gorny: int) -> int:
        kandydat = self.z_zakresu(dolny, gorny)
        if kandydat % 2 == 0:
            kandydat += 1
        while not _czy_pierwsza(kandydat):
            kandydat+=2
        return kandydat

    #zwraca jeden losowy bit jako 0 lub 1, zawsze bierzemy najwyzszy bit stanu
    def losowy_bit(self) -> str:
        if self.nastepna() >= M // 2:
            return "1"
        return "0"

    def losowa_liczba_pierwsza_bitowa(self, n: int) -> str:
        if n < 2:
            raise Exception("Nie istnieje liczba pierwsza zapisana na mniej niż 2 bitach!")

        while True:
            # pierwszy bit zawsze 1, dzięki temu liczba ma dokładnie n bitów
            kandydat = "1"
            for i in range(n - 1):
                kandydat += self.losowy_bit()

            if n >= 3:
                kandydat = kandydat[:-1] + "1"

            if czy_pierwsza_miller_rabin(_bin_na_dec(kandydat)):
                return kandydat

