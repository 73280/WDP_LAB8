import numpy as np
macierz = np.random.randint(1,50, size=(5,5))
print(macierz)

liczba = (macierz > 20).sum()
print("\nLiczba elementów większych od 20:", liczba)

srednia = macierz.mean()
print("\nŚrednia z elementów macierzy:", srednia)
