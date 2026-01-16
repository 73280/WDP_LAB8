import numpy as np
lista = [128, 64, 32, 16, 8, 4, 2, 1]
liczba = [1, 0, 0, 0, 0, 0, 0, 1]

wagi = np.array(lista)
liczba_bin = np.array(liczba)
print(liczba_bin)

def wartosc_liczby_bin(wagi_arr, liczba_bin_arr):
    wartosc_dziesietna = np.sum(wagi_arr * liczba_bin_arr)
    return int(wartosc_dziesietna)

print("Wynik to:", wartosc_liczby_bin(wagi, liczba_bin))