# Moduł RSA (C++)

Własna implementacja szkolnego RSA (bez dopełnienia) z arytmetyką dużych liczb binarnych napisaną od zera (mnożenie Karatsuby, rozszerzony algorytm Euklidesa, deszyfrowanie CRT wzorem Garnera).

## Struktura katalogu

* **`dzialania_binarne.hpp`** – arytmetyka dużych liczb binarnych ze znakiem (dodawanie, odejmowanie, porównywanie, dzielenie pisemne z resztą, mnożenie zwykłe oraz algorytmem Karatsuby).
* **`kodowanie_znakow.hpp`** – konwersja wiadomości tekstowych (w tym polskich znaków) na 64-bitowe (8-znakowe) bloki binarne i odwrotnie.
* **`rsa_duze_liczby.hpp`** – operacje kryptograficzne i teorioliczbowe na pojedynczych blokach/liczbach (szybkie potęgowanie modulo, prosty i rozszerzony algorytm Euklidesa, szyfrowanie bloku i deszyfrowanie CRT).
* **`rsa_wiadomosci.hpp`** – główne funkcje wysokiego poziomu: wyliczanie klucza prywatnego oraz szyfrowanie i deszyfrowanie całych wiadomości tekstowych.
* **`cli.cpp`** – interfejs wiersza poleceń (CLI) przeznaczony do wywoływania z innych modułów projektu / API.
* **`benchmark.cpp`** – samodzielny program testowy mierzący czasy generowania klucza, szyfrowania i deszyfrowania (domyślnie dla modułu 512-bitowego).

## Kompilacja

> **Ważne:** zawsze kompiluj z flagą optymalizacji **`-O3`** (przyspiesza działanie ponad 25-krotnie). Każdy kompiluje plik wykonywalny pod swój system operacyjny.

Będąc w katalogu `kod_cpp/`:

```bash
# Program CLI dla API (Linux / macOS / WSL):
g++ -O3 cli.cpp -o cli

# Na Windowsie (MinGW / MSYS2):
g++ -O3 cli.cpp -o cli.exe

# Opcjonalnie – benchmark czasowy:
g++ -O3 benchmark.cpp -o benchmark
```

## Użycie `cli` (np. z poziomu API)

Program przyjmuje **dokładnie jeden argument** określający tryb działania, a wszystkie klucze i wiadomości wczytuje **linia po linii ze standardowego wejścia (`stdin`)** (obsługuje zarówno końce linii `\n`, jak i `\r\n`). Wszystkie liczby przekazywane są jako napisy binarne (np. `"10000000000000001"`).

* **Sukces (kod wyjścia `0`):** na `stdout` trafia wyłącznie czysty wynik.
* **Błąd (kod wyjścia `1`):** komunikat wyjątku trafia na `stderr`.

### Dostępne tryby

| Tryb | Linie na wejściu (`stdin`) | Linie na wyjściu (`stdout`) | Zastosowanie |
| :--- | :--- | :--- | :--- |
| `keygen` | 1: `p`<br>2: `q`<br>3: `e` | 1: `n` ($p \cdot q$)<br>2: `d` (klucz prywatny) | Wyliczenie modułu i klucza prywatnego z liczb pierwszych z RNG |
| `encrypt` | 1: `e`<br>2: `n`<br>3: `wiadomosc_tekstowa` | 1: `szyfrogram_binarny` | Szyfrowanie wiadomości tekstowej w komunikatorze |
| `decrypt` | 1: `d`<br>2: `p`<br>3: `q`<br>4: `szyfrogram_binarny` | 1: `wiadomosc_tekstowa` | Deszyfrowanie wiadomości tekstowej (CRT) |
| `encrypt-raw` | 1: `e`<br>2: `n`<br>3: `liczba_binarna` | 1: `szyfrogram_binarny` | Szyfrowanie pojedynczej liczby (do demonstracji ataków) |
| `decrypt-raw` | 1: `d`<br>2: `p`<br>3: `q`<br>4: `szyfrogram_binarny` | 1: `liczba_binarna` | Deszyfrowanie pojedynczej liczby bez dekodowania znaków (do ataków) |

### Szybki przykład wywołania w terminalu

```bash
# Generowanie n oraz d dla małych liczb pierwszych p=11 (1011), q=13 (1101), e=7 (111):
printf '%s\n' "1011" "1101" "111" | ./cli keygen
```
