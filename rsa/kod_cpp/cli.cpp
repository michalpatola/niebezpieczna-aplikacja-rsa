#include <iostream>
#include <string>
#include <deque>
#include <stdexcept>
#include "kodowanie_znakow.hpp"
#include "rsa_wiadomosci.hpp"
#include "dzialania_binarne.hpp"
#include "rsa_duze_liczby.hpp"


// bezpieczne wczytanie jednej linii ze stdin (usuwa '\r' z Windowsowego CRLF)
std::string wczytaj_linie()
{
    std::string linia;
    if(!std::getline(std::cin, linia))
    {
        throw std::runtime_error("Brak oczekiwanych danych na standardowym wejściu (stdin)!");
    }
    if(!linia.empty() && linia.back() == '\r')
    {
        linia.pop_back();
    }
    return linia;
}


// argv przechowuje argumenty wywołania programu
int main(int argc, char* argv[])
{
    if(argc != 2)
    {
        std::cerr << "Uzycie: " << argv[0] << " <keygen|encrypt|decrypt|encrypt-raw|decrypt-raw>\n";
        return 1;
    }

    std::string tryb = argv[1];

    // dopiero tutaj przechwytujemy wszystkie wyjątki, które rzucałem z różnych funkcji i z różnych plików
    try
    {
        // nie używam instrukcji switch, bo nie obsługuje ona napisów jako argumentów
        if(tryb == "keygen")
        {
            // wyliczanie modułu systemu oraz klucza prywatnego z podanych p, q i e
            // stdin (3 linie): p, q, e
            // stdout (2 linie): n, d  (zwracamy też n = p*q, żeby API nie musiało samo mnożyć dużych liczb!)

            std::string p = wczytaj_linie();
            std::string q = wczytaj_linie();
            std::string e = wczytaj_linie();

            std::deque<char> p_kolejka = zamien_string_na_deque(p);
            std::deque<char> q_kolejka = zamien_string_na_deque(q);
            std::deque<char> e_kolejka = zamien_string_na_deque(e);

            std::deque<char> d_kolejka = znajdz_klucz_prywatny(p_kolejka, q_kolejka, e_kolejka);
            std::deque<char> n_kolejka = pomnoz_karatsuby(p_kolejka, q_kolejka);

            std::cout << zamien_deque_na_string(n_kolejka) << "\n" << zamien_deque_na_string(d_kolejka) << "\n";
        }
        else if(tryb == "encrypt")
        {
            // szyfrowanie wiadomości tekstowej przy użyciu klucza publicznego
            // stdin (3 linie): e, n, wiadomosc_tekstowa
            // stdout (1 linia): szyfrogram_binarny

            std::string e = wczytaj_linie();
            std::string n = wczytaj_linie();
            std::string m = wczytaj_linie();

            std::deque<char> e_kolejka = zamien_string_na_deque(e);
            std::deque<char> n_kolejka = zamien_string_na_deque(n);

            std::cout << zaszyfruj_wiadomosc(m, e_kolejka, n_kolejka) << "\n";
        }
        else if(tryb == "decrypt")
        {
            // deszyfrowanie wiadomości tekstowej przy użyciu klucza prywatnego oraz p i q (CRT)
            // stdin (4 linie): d, p, q, szyfrogram_binarny
            // stdout (1 linia): odszyfrowana_wiadomosc_tekstowa

            std::string d = wczytaj_linie();
            std::string p = wczytaj_linie();
            std::string q = wczytaj_linie();
            std::string c = wczytaj_linie();

            std::deque<char> d_kolejka = zamien_string_na_deque(d);
            std::deque<char> p_kolejka = zamien_string_na_deque(p);
            std::deque<char> q_kolejka = zamien_string_na_deque(q);

            std::cout << odszyfruj_wiadomosc(c, d_kolejka, p_kolejka, q_kolejka) << "\n";
        }
        else if(tryb == "encrypt-raw")
        {
            // szyfrowanie pojedynczej liczby binarnej (przydatne do demonstracji ataków)
            // stdin (3 linie): e, n, liczba_binarna
            // stdout (1 linia): szyfrogram_binarny

            std::string e = wczytaj_linie();
            std::string n = wczytaj_linie();
            std::string m = wczytaj_linie();

            std::deque<char> e_kolejka = zamien_string_na_deque(e);
            std::deque<char> n_kolejka = zamien_string_na_deque(n);
            std::deque<char> m_kolejka = zamien_string_na_deque(m);

            std::deque<char> c_kolejka = zaszyfruj_rsa(m_kolejka, e_kolejka, n_kolejka);
            std::cout << zamien_deque_na_string(c_kolejka) << "\n";
        }
        else if(tryb == "decrypt-raw")
        {
            // deszyfrowanie pojedynczej liczby binarnej bez dekodowania znaków (do ataków)
            // stdin (4 linie): d, p, q, szyfrogram_binarny
            // stdout (1 linia): odszyfrowana_liczba_binarna

            std::string d = wczytaj_linie();
            std::string p = wczytaj_linie();
            std::string q = wczytaj_linie();
            std::string c = wczytaj_linie();

            std::deque<char> d_kolejka = zamien_string_na_deque(d);
            std::deque<char> p_kolejka = zamien_string_na_deque(p);
            std::deque<char> q_kolejka = zamien_string_na_deque(q);
            std::deque<char> c_kolejka = zamien_string_na_deque(c);

            std::deque<char> minus_jeden = {'-', '1'};
            std::deque<char> d_p_kolejka = podziel_calkowice_z_reszta(d_kolejka, dodaj(p_kolejka, minus_jeden))[1];
            std::deque<char> d_q_kolejka = podziel_calkowice_z_reszta(d_kolejka, dodaj(q_kolejka, minus_jeden))[1];
            std::deque<char> q_inv_kolejka = rozszerzony_algorytm_euklidesa(q_kolejka, p_kolejka);

            std::deque<char> m_kolejka = odszyfruj_rsa(c_kolejka, p_kolejka, q_kolejka, d_p_kolejka, d_q_kolejka, q_inv_kolejka);
            std::cout << zamien_deque_na_string(m_kolejka) << "\n";
        }
        else
        {
            throw std::runtime_error("Nieznany tryb: " + tryb);
        }
    }
    catch(const std::exception& blad)
    {
        std::cerr << blad.what() << "\n";
        return 1;
    }

    return 0;
}