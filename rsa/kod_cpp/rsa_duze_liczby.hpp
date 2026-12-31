#pragma once

#include <deque>
#include <vector>
#include <utility>
#include <stdexcept>
#include "dzialania_binarne.hpp"


// oblicza a^n mod m
std::deque<char> szybkie_potegowanie_modulo(std::deque<char> a, std::deque<char> n, std::deque<char>& m)
{
    std::deque<char> wynik = {'1'};
    std::deque<char> zero = {'0'};

    while(porownaj(n, zero) == 1)
    {
        if(n.back() == '1')
        {
            wynik = podziel_calkowice_z_reszta(pomnoz_karatsuby(wynik, a), m)[1];
        }
        a = podziel_calkowice_z_reszta(pomnoz_karatsuby(a, a), m)[1];
        podziel_calkowice_przez_2(n);
    }

    return wynik;
}


// znajduje NWD(a,b)
std::deque<char> prosty_algorytm_euklidesa(std::deque<char> a, std::deque<char> b)
{
    std::deque<char> zero = {'0'};
    std::deque<char> r;

    while(porownaj(b, zero) == 1)
    {
        r = podziel_calkowice_z_reszta(a, b)[1];
        a = b;
        b = r;
    }

    return a;
}


// zwraca tablicę kolejnych ilorazów
std::vector<std::deque<char>> zwroc_tablice_ilorazow(std::deque<char> a, std::deque<char> b)
{
    std::vector<std::deque<char>> Q;
    std::deque<char> jeden = {'1'};
    std::vector<std::deque<char>> wynik_dzielenia;

    // chcemy, żeby zawsze pierwsza liczba była niemniejsza od drugiej
    if(porownaj(a, b) == -1)
    {
        std::swap(a, b);
    }

    // b w końcu stanie się jedynką, bo a i b są względnie pierwsze (sprawdzamy to gdzie indziej)
    while(porownaj(b, jeden) == 1)
    {
        wynik_dzielenia = podziel_calkowice_z_reszta(a, b);
        Q.push_back(wynik_dzielenia[0]);
        a = b;
        b = wynik_dzielenia[1];
    }

    return Q;
}


// zwraca x takie, że x * a + y * m = 1 (mod m), czyli oblicza a^(-1)
std::deque<char> rozszerzony_algorytm_euklidesa(std::deque<char>& a, std::deque<char>& m)
{
    std::vector<std::deque<char>> Q = zwroc_tablice_ilorazow(a, m);
    std::deque<char> x = Q.back();
    zmien_znak_liczby(x);
    std::deque<char> y = {'1'};
    std::deque<char> tymczasowa;
    std::deque<char> skladnik;

    // zauważyłem, jak współczynniki przy coraz wcześniejszych parach reszt zależą od poprzedniej pary współczynników, rozpisując sobie na przykładzie
    for(int i = Q.size() - 2; i >= 0; i--)
    {
        tymczasowa = x;
        skladnik = pomnoz_karatsuby(x, Q[i]);
        zmien_znak_liczby(skladnik);
        x = dodaj(y, skladnik);
        y = tymczasowa;
    }

    return podziel_calkowice_z_reszta(x, m)[1]; // modulo jest po to, żeby x był ze zbioru {0, 1, 2, ..., m - 1}
}


// szyfruje blok wiadomości za pomocą RSA
std::deque<char> zaszyfruj_rsa(std::deque<char>& tekst_jawny, std::deque<char>& klucz_publiczny, std::deque<char>& modul_systemu)
{
    usun_zera_wiodace(tekst_jawny);
    usun_zera_wiodace(klucz_publiczny);
    usun_zera_wiodace(modul_systemu);
    std::deque<char> zero = {'0'};
    std::deque<char> jeden = {'1'};

    if(porownaj(tekst_jawny, zero) == -1 || porownaj(tekst_jawny, modul_systemu) >= 0)
    {
        throw std::runtime_error("Wiadomość musi być większa lub równa 0 i mniejsza od modułu systemu!");
        // inaczej nie będzie się dało jednoznacznie odszyfrować szyfrogramu
    }

    std::deque<char> nwd = prosty_algorytm_euklidesa(tekst_jawny, modul_systemu);
    if(porownaj(nwd, jeden) != 0)
    {
        throw std::runtime_error("Wiadomość musi być względnie pierwsza z modułem systemu!");
        // inaczej łatwo wyliczyć klucz prywatny z C oraz N = p * q
    }

    std::deque<char> szyfrogram = szybkie_potegowanie_modulo(tekst_jawny, klucz_publiczny, modul_systemu);

    if(porownaj(szyfrogram, tekst_jawny) == 0)
    {
        throw std::runtime_error("Ale pech! Szyfrogram wyszedł taki sam jak tekst jawny (niedopuszczalne)! Wybierz inny tekst jawny (wiadomość M)!");
    }

    return szyfrogram;
}


// odszyfrowuje blok wiadomości za pomocą RSA
// użycie CRT (wzoru Garnera) skróciło czas deszyfrowania kilkukrotnie
std::deque<char> odszyfruj_rsa(std::deque<char>& szyfrogram, std::deque<char>& klucz_prywatny, std::deque<char>& p, std::deque<char>& q)
{
    usun_zera_wiodace(szyfrogram);
    usun_zera_wiodace(klucz_prywatny);
    usun_zera_wiodace(p);
    usun_zera_wiodace(q);
    std::deque<char> minus_jeden = {'-', '1'};
    std::deque<char> suma;

    suma = dodaj(p, minus_jeden);
    std::deque<char> d_p = podziel_calkowice_z_reszta(klucz_prywatny, suma)[1];
    suma = dodaj(q, minus_jeden);
    std::deque<char> d_q = podziel_calkowice_z_reszta(klucz_prywatny, suma)[1];
    std::deque<char> q_inv = rozszerzony_algorytm_euklidesa(q, p);

    std::deque<char> m_1 = szybkie_potegowanie_modulo(podziel_calkowice_z_reszta(szyfrogram, p)[1], d_p, p);
    std::deque<char> m_2 = szybkie_potegowanie_modulo(podziel_calkowice_z_reszta(szyfrogram, q)[1], d_q, q);
    zmien_znak_liczby(m_2);
    std::deque<char> h = podziel_calkowice_z_reszta(pomnoz_karatsuby(q_inv, dodaj(m_1, m_2)), p)[1];
    zmien_znak_liczby(m_2);

    std::deque<char> iloczyn = pomnoz_karatsuby(h, q);

    return dodaj(m_2, iloczyn);
}
