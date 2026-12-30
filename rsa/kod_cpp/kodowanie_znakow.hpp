#pragma once

#include <string>
#include <vector>
#include <stdexcept>
#include <codecvt>
#include <locale>


// zapamiętuje poprzednią konfigurację kompilatora
#pragma GCC diagnostic push
// wycisza warning o użyciu przestarzałych bibliotek
#pragma GCC diagnostic ignored "-Wdeprecated-declarations"


// Zamienia zwykły string (UTF-8 - każdy znak zajmuje 1 bajt) na u16string, w którym każdy znak zajmuje 2 bajty.
// Potrzebne dla znaków polskich, które zajmują po 2 bajty.
// Celowo używam do tego przestarzałej biblioteki codecvt, żeby było mniej kodu,
// a poza tym i tak nasza aplikacja ma być celowo wadliwa.
std::u16string string_na_u16string(std::string s)
{
    return std::wstring_convert<std::codecvt_utf8<char16_t>, char16_t>{}.from_bytes(s);
}


// zamienia u16string na zwykły string (UTF-8), który tu reprezentuje oryginalną wiadomość
std::string u16string_na_string(std::u16string s)
{
    return std::wstring_convert<std::codecvt_utf8<char16_t>, char16_t>{}.to_bytes(s);
}


// zamienia char16_t na zwykły string (UTF-8), który tu reprezentuje pojedynczy znak oryginalnej wiadomości
std::string char16_t_na_string(char16_t c)
{
    return std::wstring_convert<std::codecvt_utf8<char16_t>, char16_t>{}.to_bytes(c);
}


// przywraca poprzednią konfigurację kompilatora
#pragma GCC diagnostic pop


// napis zawierający wszystkie znaki obsługiwane przez nasz komunikator
const std::u16string DOPUSZCZONE_ZNAKI = uR"( 0123456789aąbcćdeęfghijklłmnńoópqrsśtuvwxyzźżAĄBCĆDEĘFGHIJKLŁMNŃOÓPQRSŚTUVWXYZŹŻ`~!@#$%^&*()-_=+[]{}\|;:'",.<>/?)";


// konwertuje liczbę dziesiętną na binarną
std::string dec_na_bin(int dziesietna)
{
    std::string binarna;

    if(dziesietna == 0)
    {
        binarna.push_back('0');
    }

    while(dziesietna > 0)
    {
        char reszta = char(dziesietna % 2 + '0');
        binarna = reszta + binarna;
        dziesietna /= 2;
    }

    return binarna;
}


// konwertuje liczbę binarną na dziesiętną
int bin_na_dec(std::string binarna)
{
    int dziesietna = 0;
    int obecna_potega_dwojki = 1;

    for(int i = binarna.size() - 1; i >= 0; i--)
    {
        if(binarna[i] == '1')
        {
            dziesietna += obecna_potega_dwojki;
        }
        obecna_potega_dwojki *= 2;
    }

    return dziesietna;
}


// zamienia znak na ciąg 8 bitów (1 bajt)
std::string zakoduj_znak(char16_t znak)
{
    int indeks = DOPUSZCZONE_ZNAKI.find(znak);

    if(indeks == -1)
    {
        throw std::runtime_error("Kodowany znak musi być na dozwolonej liście!");
    }

    // dopuszczone znaki są kodowane w podanej kolejności od zera
    // wystarczyłoby 7 bitów, ale zapasowo wszystkie kody będą ośmiobitowe
    // +128, żeby kod każdego znaku zaczynał się od bitu 1 (uprości to dekodowanie oraz wyeliminuje trywialne punkty stałe szyfrowania)
    return dec_na_bin(indeks + 128);
}


// sprawdza, czy ciąg znaków składa się z samych zer i jedynek
bool czy_liczba_binarna(std::string liczba)
{
    for(int i = 0; i < liczba.size(); i++)
    {
        if(liczba[i] != '0' && liczba[i] != '1')
        {
            return false;
        }
    }

    return true;
}


// zamienia ciąg bitów na odpowiadający mu znak
std::string odkoduj_znak(std::string bity)
{
    if(!czy_liczba_binarna(bity))
    {
        throw std::runtime_error("Nie można odkodować ciągu znaków innego niż binarnego!");
    }

    int indeks = bin_na_dec(bity) - 128; // -128, bo w funkcji zakoduj_znak było +128

    if(indeks >= DOPUSZCZONE_ZNAKI.size())
    {
        throw std::runtime_error("Brak znaku o podanym ciągu bitów na dozwolonej liście!");
    }

    return char16_t_na_string(DOPUSZCZONE_ZNAKI[indeks]);
}


// koduje tekst jawny zgodnie z poniższymi zasadami:
// 1. tekst jawny będzie dzielony na bloki ośmioznakowe (czyli 64-bitowe) w celu szyfrowania
// 2. zakodowany blok składa się ze sklejonych zakodowanych kolejnych znaków wiadomości
// 3. zakodowana wiadomość jest wektorem, którego elementami są kolejne bloki (ostatni może być niepełny, ale to nie szkodzi)
std::vector<std::string> zakoduj_wiadomosc(std::string& wiadomosc)
{
    std::u16string wiadomosc_u16 = string_na_u16string(wiadomosc);
    std::vector<std::string> zakodowana;
    int dlugosc_wiadomosci = wiadomosc_u16.size();
    std::string blok = "";

    int i = 0;
    while(i < dlugosc_wiadomosci)
    {
        blok += zakoduj_znak(wiadomosc_u16[i]);
        i += 1;

        if(i % 8 == 0)
        {
            zakodowana.push_back(blok);
            blok = "";
        }
    }

    if(blok != "")
    {
        zakodowana.push_back(blok);
    }

    return zakodowana;
}


// odkodowuje odszyfrowaną wiadomość
// każdy blok koduje 8 znaków (poza ostatnim, który może być krótszy)
std::string odkoduj_wiadomosc(std::vector<std::string>& wiadomosc)
{
    std::string odkodowana = "";
    std::string blok;
    std::string znak;
    int liczba_blokow = wiadomosc.size();
    int dlugosc_bloku;
    int j;

    for(int i = 0; i < liczba_blokow; i++)
    {
        blok = wiadomosc[i];
        dlugosc_bloku = blok.size();
        znak = "";

        j = 0;
        while(j < dlugosc_bloku)
        {
            znak += blok[j];
            j += 1;
            if(j % 8 == 0)
            {
                odkodowana += odkoduj_znak(znak);
                znak = "";
            }
        }
    }

    return odkodowana;
}
