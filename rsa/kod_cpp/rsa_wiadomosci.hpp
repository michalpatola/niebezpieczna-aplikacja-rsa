#pragma once

#include <deque>
#include <vector>
#include <string>
#include <stdexcept>
#include "kodowanie_znakow.hpp"
#include "dzialania_binarne.hpp"
#include "rsa_duze_liczby.hpp"


// znajduje klucz prywatny d, czyli odwrotność e w modulo (p-1)*(q-1)
std::deque<char> znajdz_klucz_prywatny(std::deque<char>& p, std::deque<char>& q, std::deque<char>& e)
{
    usun_zera_wiodace(p);
    usun_zera_wiodace(q);
    usun_zera_wiodace(e);

    if(porownaj(p, q) == 0)
    {
        throw std::runtime_error("p oraz q muszą być różne od siebie!");
        // inaczej wzór na fi byłby inny ((fi = p*(p-1)) oraz złamanie N byłoby trywialne
    }

    std::deque<char> minus_jeden = {'-', '1'};
    std::deque<char> fi = pomnoz_karatsuby(dodaj(p, minus_jeden), dodaj(q, minus_jeden));

    // pierwszość sprawdza funkcja generująca p i q

    std::deque<char> jeden = {'1'};

    if(porownaj(e, jeden) <= 0 || porownaj(e, fi) >= 0)
    {
        throw std::runtime_error("e musi być większe od 1 i mniejsze od (p - 1) * (q - 1)");
    }

    std::deque<char> nwd = prosty_algorytm_euklidesa(e, fi);

    if(porownaj(nwd, jeden) != 0)
    {
        throw std::runtime_error("e musi być względnie pierwsze z (p - 1) * (q - 1)");
    }

    std::deque<char> d = rozszerzony_algorytm_euklidesa(e, fi);

    if(porownaj(d, e) == 0)
    {
        throw std::runtime_error("Ale pech! Klucz prywatny wyszedł taki sam jak publiczny (niedopuszczalne)! Wybierz inny klucz publiczny (wykładnik e)!");
    }

    return d;
}


/*
szyfruje wiadomość tekstową przy użyciu RSA
każdy blok tekstu jawnego po zaszyfrowaniu jest dopełniany zerami wiodącymi do długości modułu systemu
szyfrogram powstaje ze sklejenia tych dopełnionych po zaszyfrowaniu bloków, bo najłatwiej będzie przesłać ciąg znaków
*/
std::string zaszyfruj_wiadomosc(std::string& wiadomosc, std::deque<char>& klucz_publiczny, std::deque<char>& modul_systemu)
{
    usun_zera_wiodace(modul_systemu);
    
    std::vector<std::deque<char>> bloki = zakoduj_wiadomosc(wiadomosc);
    std::deque<char> szyfrogram;
    std::deque<char> zaszyfrowany_blok;
    int ile_zer;
    int dlugosc_modulu_systemu = modul_systemu.size();

    int liczba_blokow = bloki.size();

    for(int i = 0; i < liczba_blokow; i++)
    {
        zaszyfrowany_blok = zaszyfruj_rsa(bloki[i], klucz_publiczny, modul_systemu);
        ile_zer = dlugosc_modulu_systemu - zaszyfrowany_blok.size();

        for(int j = 0; j < ile_zer; j++)
        {
            zaszyfrowany_blok.push_front('0');
        }

        for(int j = 0; j < dlugosc_modulu_systemu; j++)
        {
            szyfrogram.push_back(zaszyfrowany_blok[j]);
        }
    }

    return zamien_deque_na_string(szyfrogram);
}


// odszyfrowuje wiadomość, będącą ciągiem binarnym, przy użyciu RSA
std::string odszyfruj_wiadomosc(std::string& szyfrogram, std::deque<char>& klucz_prywatny, std::deque<char>& p, std::deque<char>& q)
{
    usun_zera_wiodace(klucz_prywatny);
    usun_zera_wiodace(p);
    usun_zera_wiodace(q);

    std::deque<char> minus_jeden = {'-', '1'};
    std::deque<char> d_p = podziel_calkowice_z_reszta(klucz_prywatny, dodaj(p, minus_jeden))[1];
    std::deque<char> d_q = podziel_calkowice_z_reszta(klucz_prywatny, dodaj(q, minus_jeden))[1];
    std::deque<char> q_inv = rozszerzony_algorytm_euklidesa(q, p);

    std::deque<char> modul_systemu = pomnoz_karatsuby(p, q);
    int dlugosc_modulu_systemu = modul_systemu.size();
    std::vector<std::deque<char>> tekst_jawny;
    std::deque<char> blok;

    int i = 0;
    while(i < szyfrogram.size())
    {
        blok.push_back(szyfrogram[i]);
        i += 1;

        if(i % dlugosc_modulu_systemu == 0)
        {
            tekst_jawny.push_back(odszyfruj_rsa(blok, p, q, d_p, d_q, q_inv));
            blok.clear();
        }
    }

    return odkoduj_wiadomosc(tekst_jawny);
}
