#include <iostream>
#include <deque>
#include <string>
#include <chrono>
#include "kodowanie_znakow.hpp"
#include "dzialania_binarne.hpp"
#include "rsa_wiadomosci.hpp"


// czasy wykonania operacji dla modułu 512-bitowego
int main()
{
    std::string p = "1100111001100001100001110100011001011110101011011111100111011100011110010011110101101111100000000000110101000011111100100110000110001101101110111100010101110101110011001000111011111010110110010010000010011100101011101101011010100011111001000010001001101111";
    std::string q = "1100101000001101010000010010011000010000100011001110001110111001110011111110101111101001100100011110101100100100000011010001011111111001000110100011110111000011111101110000001001000101000011011111101001110000010010111001110011000001111110111000110110100001";
    std::string e = "10000000000000001";
    std::deque<char> p_kolejka = zamien_string_na_deque(p);
    std::deque<char> q_kolejka = zamien_string_na_deque(q);
    std::deque<char> e_kolejka = zamien_string_na_deque(e);

    std::deque<char> n_kolejka = pomnoz_karatsuby(p_kolejka, q_kolejka);
    std::string n = zamien_deque_na_string(n_kolejka);
    std::cout << "n: " << n << "\n";

    auto start = std::chrono::steady_clock::now();
    std::deque<char> d_kolejka = znajdz_klucz_prywatny(p_kolejka, q_kolejka, e_kolejka);
    auto stop = std::chrono::steady_clock::now();
    auto czas_us = std::chrono::duration_cast<std::chrono::microseconds>(stop - start);
    std::cout << "czas obliczenia d: " << czas_us.count() << " us\n";
    std::string d = zamien_deque_na_string(d_kolejka);
    std::cout << "d: " << d << "\n";

    std::string m = "Ala ma kota. Siema! Co tam słychać?";
    start = std::chrono::steady_clock::now();
    std::string c = zaszyfruj_wiadomosc(m, e_kolejka, n_kolejka);
    stop = std::chrono::steady_clock::now();
    auto czas_ms = std::chrono::duration_cast<std::chrono::milliseconds>(stop - start);
    std::cout << "czas obliczenia c: " << czas_ms.count() << " ms\n";
    std::cout << "c: " << c << "\n";

    start = std::chrono::steady_clock::now();
    std::string odszyfrowana = odszyfruj_wiadomosc(c, d_kolejka, p_kolejka, q_kolejka);
    stop = std::chrono::steady_clock::now();
    czas_ms = std::chrono::duration_cast<std::chrono::milliseconds>(stop - start);
    std::cout << "czas odszyfrowania c: " << czas_ms.count() << " ms\n";
    std::cout << "odszyfrowana: " << odszyfrowana << "\n";

    return 0;
}