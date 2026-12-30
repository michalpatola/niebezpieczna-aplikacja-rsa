#include <string>
#include <deque>
#include <stdexcept>
#include <utility>
#include <vector>
#include <algorithm>
#include "kodowanie_znakow.hpp"


// Liczby ujemne kodowane są zwyczajnie przez dodanie znaku "-" na początku liczby.


// zamienia liczbę z ciągu znaków (string) na kolejkę obustronną (deque)
/*
używam deque do wymagających obliczeniowo operacji, bo daje ona:
dostęp do dowolnego elementu po indeksie,
dodawanie/usuwanie elementu na końcu oraz
dodawanie/usuwanie elementu na początku
wszystko w czasie stałym
*/
std::deque<char> zamien_string_na_deque(std::string& napis)
{
    std::deque<char> kolejka;

    for(int i = 0; i < napis.length(); i++)
    {
        kolejka.push_back(napis[i]);
    }

    return kolejka;
}


// zamienia deque na string
std::string zamien_deque_na_string(std::deque<char>& kolejka)
{
    std::string napis = "";

    for(int i = 0; i < kolejka.size(); i++)
    {
        napis += kolejka[i];
    }

    return napis;
}


// usuwa zera na początku liczby binarnej (DODATNIEJ lub UJEMNEJ)
void usun_zera_wiodace(std::deque<char>& liczba)
{
    // zamiast "" chamy mieć "0"
    if(liczba.size() == 0)
    {
        liczba.push_front('0');
        return;
    }

    bool czy_minus = false;
    int dlugosc_liczby = liczba.size();

    if(!liczba.empty() && liczba[0] == '-')
    {
        liczba.pop_front();
        czy_minus = true;
    }

    while(liczba.size() > 1 && liczba.front() == '0')
    {
        liczba.pop_front();
    }

    // nie chcemy mieć "-0"
    if(liczba.size() == 1 and liczba[0] == '0')
    {
        return;
    }

    if(czy_minus)
    {
        liczba.push_front('-');
    }
}


// dodaje dwie DODATNIE liczby binarne
std::deque<char> dodaj_dodatnie(std::deque<char>& a, std::deque<char>& b)
{
    if((!a.empty() && a[0] == '-') || (!b.empty() && b[0] == '-'))
    {
        throw std::runtime_error("Obie liczby muszą być dodatnie!");
    }

    usun_zera_wiodace(a);
    usun_zera_wiodace(b);

    int dlugosc_a = a.size();
    int dlugosc_b = b.size();

    // chcemy, żeby liczba a miała nie więcej cyfr niż liczba b
    if(dlugosc_b < dlugosc_a)
    {
        std::swap(a, b);
        std::swap(dlugosc_a, dlugosc_b);
    }

    std::deque<char> wynik;
    int przeniesienie = 0;
    int indeks_a;
    int indeks_b;
    int suma;

    // najpierw wykorzystujemy wszystkie cyfry a
    for(int i = 0; i < dlugosc_a; i++)
    {
        indeks_a = dlugosc_a - i - 1;
        indeks_b = dlugosc_b - i - 1;
        suma = int(a[indeks_a] - '0') + int(b[indeks_b] - '0') + przeniesienie;
        wynik.push_front(char(suma % 2 + '0'));
        przeniesienie = suma / 2;
    }

    // potem pozostałe cyfry b
    for(int i = dlugosc_b - dlugosc_a - 1; i >= 0; i--)
    {
        suma = int(b[i] - '0') + przeniesienie;
        wynik.push_front(char(suma % 2 + '0'));
        przeniesienie = suma / 2;
    }

    // dodajemy pozostałe przeniesienie
    wynik.push_front(char(przeniesienie + '0'));
    usun_zera_wiodace(wynik);

    return wynik;
}


// mnoży dwie DOWOLNE (zarówno dodatnie, jak i ujemne) liczby binarne w czasie O(n^2)
std::deque<char> pomnoz(std::deque<char>& a, std::deque<char>& b)
{
    usun_zera_wiodace(a);
    usun_zera_wiodace(b);

    bool czy_minus = false;

    if(a[0] == '-')
    {
        czy_minus = !czy_minus;
        a.pop_front();
    }

    if(b[0] == '-')
    {
        czy_minus = !czy_minus;
        b.pop_front();
    }

    int dlugosc_a = a.size();
    int dlugosc_b = b.size();

    if(dlugosc_b < dlugosc_a)
    {
        std::swap(a, b);
        std::swap(dlugosc_a, dlugosc_b);
    }

    std::deque<char> wynik;

    for(int i = dlugosc_a - 1; i >= 0; i--)
    {
        if(a[i] == '1')
        {
            wynik = dodaj_dodatnie(wynik, b);
        }
        b.push_back('0');
    }

    if(wynik.empty())
    {
        wynik.push_front('0');
        return wynik;
    }

    if(czy_minus)
    {
        wynik.push_front('-');
    }

    return wynik;
}


/*
działa tylko dla binarnych liczb DODATNICH: a, b
zwraca:
1 - jeśli a > b
0 - jeśli a == b
-1 - jeśli a < b
*/
int porownaj(std::deque<char>& a, std::deque<char>& b)
{
    if((!a.empty() && a[0] == '-') || (!b.empty() && b[0] == '-'))
    {
        throw std::runtime_error("Obie liczby muszą być dodatnie!");
    }

    usun_zera_wiodace(a);
    usun_zera_wiodace(b);
    int dlugosc_a = a.size();
    int dlugosc_b = b.size();

    if(dlugosc_a > dlugosc_b)
    {
        return 1;
    }

    if(dlugosc_a < dlugosc_b)
    {
        return -1;
    }

    for(int i = 0; i < dlugosc_a; i++)
    {
        if(a[i] == b[i])
        {
            continue;
        }

        if(a[i] > b[i])
        {
            return 1;
        }
        else
        {
            return -1;
        }
    }

    return 0;
}


// oblicza a - b, gdzie a oraz b to DODATNIE liczby binarne
std::deque<char> odejmij_dodatnie(std::deque<char>& a, std::deque<char>& b)
{
    if((!a.empty() && a[0] == '-') || (!b.empty() && b[0] == '-'))
    {
        throw std::runtime_error("Obie liczby muszą być dodatnie!");
    }

    usun_zera_wiodace(a);
    usun_zera_wiodace(b);

    bool czy_minus = false;

    // jeśli wynik odejmowania miałby wyjść ujemny, to zamieniamy liczby i dodajemy minus na końcu (bo a - b = - (b - a))
    if(porownaj(a, b) == -1)
    {
        czy_minus = true;
        std::swap(a, b);
    }

    int dlugosc_a = a.size();
    int dlugosc_b = b.size();

    std::deque<char> wynik;
    int indeks_a;
    int indeks_b;
    char cyfra_a;
    char cyfra_b;
    int i = 0;

    // najpierw wykorzystujemy wszystkie cyfry b
    while(i < dlugosc_b)
    {
        indeks_a = dlugosc_a - i - 1;
        indeks_b = dlugosc_b - i - 1;
        cyfra_a = a[indeks_a];
        cyfra_b = b[indeks_b];

        if(cyfra_a >= cyfra_b) // nic nie trzeba "pożyczać"
        {
            wynik.push_front(char(cyfra_a - cyfra_b + '0'));
            i += 1;
        }
        else // tutaj jest mechanizm "pożyczki"
        {
            indeks_a = dlugosc_a - i - 2;

            while(a[indeks_a] != '1') // szukamy najwcześniejszej jedynki po lewej, z której będziemy pożyczać
            {
                indeks_a -= 1;
            }

            a[indeks_a] = '0';

            // zwiększamy o 1 każde zero (poza ostatnim, czyli tym, dla którego potrzebna była pożyczka) na prawo od znalezionej jedynki
            while(indeks_a < dlugosc_a - i - 1)
            {
                indeks_a += 1;
                a[indeks_a] = '1';
            }

            a[indeks_a] = '2'; // ostatnie zero zwiększamy o 2
        }
    }

    // potem pozostałe cyfry a
    for(int i = dlugosc_a - dlugosc_b - 1; i >= 0; i--)
    {
        wynik.push_front(a[i]);
    }

    usun_zera_wiodace(wynik);

    if(czy_minus)
    {
        wynik.push_front('-');
    }

    return wynik;
}


// zwraca (-1) * liczba dla DOWOLNEJ liczby binarnej
void zmien_znak_liczby(std::deque<char>& liczba)
{
    if(liczba[0] == '-')
    {
        liczba.pop_front();
        return;
    }

    liczba.push_front('-');
}


// dodaje dwie DOWOLNE (zarówno dodatnie, jak i ujemne) liczby binarne
std::deque<char> dodaj(std::deque<char>& a, std::deque<char>& b)
{
    if(a.empty())
    {
        usun_zera_wiodace(b);
        return b;
    }

    if(b.empty())
    {
        usun_zera_wiodace(a);
        return a;
    }

    std::deque<char> wynik;

    if(a[0] != '-' && b[0] != '-')
    {
        wynik = dodaj_dodatnie(a, b);
    }

    if(a[0] == '-' && b[0] == '-')
    {
        zmien_znak_liczby(a);
        zmien_znak_liczby(b);
        wynik = dodaj_dodatnie(a, b);
        wynik.push_front('-');
    }

    if(a[0] != '-' && b[0] == '-')
    {
        zmien_znak_liczby(b);
        wynik = odejmij_dodatnie(a, b);
    }

    if(a[0] == '-' && b[0] != '-')
    {
        zmien_znak_liczby(a);
        wynik = odejmij_dodatnie(b, a);
    }

    return wynik;
}


// oblicza wynik z dzielenia całkowitego liczba przez 2 dla DOWOLNEJ liczby binarnej
void podziel_calkowice_przez_2(std::deque<char>& liczba)
{
    usun_zera_wiodace(liczba);

    int dlugosc_liczby = liczba.size();

    if(dlugosc_liczby == 1)
    {
        liczba[0] = '0';
        return;
    }

    if(dlugosc_liczby == 2 and liczba[0] == '-')
    {
        return;
    }

    liczba.pop_back();

    if(liczba[0] == '-')
    {
        std::deque<char> minus_jeden = {'-', '1'};
        liczba = dodaj(liczba, minus_jeden);
    }
}


/*
oblicza wynik z dzielenia całkowitego a przez b dla DOWOLNYCH liczb binarnych
działa zgodnie z zasadami matematyki
w szczególności podziel_calkowicie_z_reszta(a, b) nie musi się równać podziel_calkowicie_z_reszta(-a, -b)
ORAZ
oblicza resztę z dzielenia a przez b dla DOWOLNYCH liczb binarnych
działa zgodnie z zasadami matematyki (reszta z dzielenia jest zawsze nieujemna), czyli tak:
a mod b = a - b * (a // b)
*/
std::vector<std::deque<char>> podziel_calkowice_z_reszta(std::deque<char>& a, std::deque<char>& b)
{
    usun_zera_wiodace(a);
    usun_zera_wiodace(b);

    // mówi, czy trzeba dodać jeden do wyniku przed ewentualnym dodaniem minusa (podłoga z dzielenia dodatniej liczby to jak sufit po usunięciu jej minusa)
    bool czy_jeden = false;
    // mówi, czy trzeba na końcu dodać minus do wyniku
    bool czy_minus = false;

    if(a[0] == '-')
    {
        czy_minus = !czy_minus;
        czy_jeden = true;
        a.pop_front();
    }

    if(b[0] == '-')
    {
        czy_minus = !czy_minus;
        b.pop_front();
    }

    int dlugosc_a = a.size();
    int dlugosc_b = b.size();

    if(dlugosc_b == 1 && b[0] == '0')
    {
        throw std::runtime_error("Nie można dzielić przez zero!");
    }

    std::vector<std::deque<char>> wynik;
    std::deque<char> iloraz;
    std::deque<char> reszta;

    // jeśli dzielna jest mniejsza od dzielnika, to od razu można podać wynik
    if(porownaj(a, b) == -1)
    {
        if(czy_jeden)
        {
            zmien_znak_liczby(a);
            reszta = dodaj(b, a);

            if(czy_minus)
            {
                iloraz = {'-', '1'};
                wynik.push_back(iloraz);
                wynik.push_back(reszta);
                return wynik;
            }

            iloraz = {'1'};
            wynik.push_back(iloraz);
            wynik.push_back(reszta);
            return wynik;
        }

        iloraz = {'0'};
        wynik.push_back(iloraz);
        wynik.push_back(a);
        return wynik;
    }

    // zrezygnowałem z wyszukiwania binarnego wyniku i zastosowałem schemat znany z dzielenia w słupku
    // zbiło to złożoność dzielenia (oraz przede wszystkim modulo!) z O(n^3) na O(n^2)
    std::deque<char> wycinek_a;
    for(int i = 0; i < dlugosc_b; i++)
    {
        wycinek_a.push_back(a[i]);
    }

    if(porownaj(wycinek_a, b) >= 0)
    {
        iloraz = {'1'};
        reszta = odejmij_dodatnie(wycinek_a, b);
    }
    else
    {
        iloraz = {'0'};
        reszta = wycinek_a;
    }
    
    int indeks_a = dlugosc_b;
    while(indeks_a < dlugosc_a)
    {
        reszta.push_back(a[indeks_a]);

        if(porownaj(reszta, b) >= 0)
        {
            iloraz.push_back('1');
            reszta = odejmij_dodatnie(reszta, b);
        }
        else
        {
            iloraz.push_back('0');
        }

        indeks_a += 1;
    }

    // ostateczne modyfikacje wyniku
    if(czy_jeden)
    {
        std::deque<char> jeden = {'1'};
        iloraz = dodaj_dodatnie(iloraz, jeden);
        jeden = {'1'}; // bo mogło zostać zamienione miejscami w pamięci ze zmienną iloraz
        reszta = dodaj_dodatnie(reszta, jeden);
    }

    if(czy_minus)
    {
        iloraz.push_front('-');
    }

    usun_zera_wiodace(iloraz);
    usun_zera_wiodace(reszta);

    wynik.push_back(iloraz);
    wynik.push_back(reszta);

    return wynik;
}


// przesunięcie bitowe liczby a o n pozycji w lewo
void przesun_w_lewo(std::deque<char>& a, int n)
{
    for(int i = 0; i < n; i++)
    {
        a.push_back('0');
    }
}


// zwraca (len(a) - n) pierwszych i n ostatnich cyfr liczby binarnej
std::vector<std::deque<char>> podziel_na_czesci(std::deque<char>& a, int n)
{
    int dlugosc_a = a.size();
    int indeks_konca = dlugosc_a - n;
    std::vector<std::deque<char>> wynik;

    if(indeks_konca <= 0)
    {
        std::deque<char> zero = {'0'};
        wynik.push_back(zero);
        wynik.push_back(a);
        return wynik;
    }

    std::deque<char> lewa_czesc;
    std::deque<char> prawa_czesc;

    for(int i = 0; i < indeks_konca; i++)
    {
        lewa_czesc.push_back(a[i]);
    }

    for(int i = indeks_konca; i < dlugosc_a; i++)
    {
        prawa_czesc.push_back(a[i]);
    }

    wynik.push_back(lewa_czesc);
    wynik.push_back(prawa_czesc);

    return wynik;
}


// funkcja rekurencyjna dla poniższej funkcji pomnoz_karatsuby
// zwraca wynik mnożenia dwóch dodatnich liczb a i b
// dlugosc_odciecia to dlugosc liczby, poniżej której przechodzimy na zwykłe mnożenie (przyspieszenie ze względu na narzut rekurencji)
// wartość dlugosc_odciecia = ? została wyznaczona eksperymentalnie
std::deque<char> rekurencja_karatsuby(std::deque<char>& a, std::deque<char>& b)
{
    int dlugosc_a = a.size();
    int dlugosc_b = b.size();
    int n = std::max(dlugosc_a, dlugosc_b);
    int m = n / 2;

    std::vector<std::deque<char>> podzial_a_na_czesci = podziel_na_czesci(a, m);
    std::deque<char> lewa_polowa_a = podzial_a_na_czesci[0];
    std::deque<char> prawa_polowa_a = podzial_a_na_czesci[1];

    std::vector<std::deque<char>> podzial_b_na_czesci = podziel_na_czesci(b, m);
    std::deque<char> lewa_polowa_b = podzial_b_na_czesci[0];
    std::deque<char> prawa_polowa_b = podzial_b_na_czesci[1];

    int dlugosc_odciecia = 32;

    if(m <= dlugosc_odciecia)
    {
        return pomnoz(a, b);
    }

    std::deque<char> z_2 = rekurencja_karatsuby(lewa_polowa_a, lewa_polowa_b);
    std::deque<char> z_0 = rekurencja_karatsuby(prawa_polowa_a, prawa_polowa_b);
    std::deque<char> suma1 = dodaj_dodatnie(lewa_polowa_a, prawa_polowa_a);
    std::deque<char> suma2 = dodaj_dodatnie(lewa_polowa_b, prawa_polowa_b);
    std::deque<char> p = rekurencja_karatsuby(suma1, suma2);
    std::deque<char> roznica = odejmij_dodatnie(p, z_2);
    std::deque<char> z_1 = odejmij_dodatnie(roznica, z_0);

    przesun_w_lewo(z_2, 2 * m);
    przesun_w_lewo(z_1, m);

    std::deque<char> suma = dodaj_dodatnie(z_2, z_1);

    return dodaj_dodatnie(suma, z_0);
}


// mnoży dwie DOWOLNE (zarówno dodatnie, jak i ujemne) liczby binarne w czasie O(n^(log2(3)))
// obecnie jest tylko trochę szybsza od funkcji pomnoz, ale po przepisaniu do C++ różnica może być większa
std::deque<char> pomnoz_karatsuby(std::deque<char>& a, std::deque<char>& b)
{
    usun_zera_wiodace(a);
    usun_zera_wiodace(b);

    bool czy_minus = false;

    if(a[0] == '-')
    {
        czy_minus = !czy_minus;
        a.pop_front();
    }

    if(b[0] == '-')
    {
        czy_minus = !czy_minus;
        b.pop_front();
    }

    std::deque<char> wynik = rekurencja_karatsuby(a, b);

    if(wynik.empty())
    {
        wynik.push_front('0');
        return wynik;
    }

    if(czy_minus)
    {
        wynik.push_front('-');
    }

    return wynik;
}
