import numpy as np
macierz = np.zeros((3,3), dtype=int)
print(macierz)

macierz = np.zeros((3,3), dtype=int)
macierz[2, :] = 1
print("\nA \n", macierz)

macierz = np.zeros((3,3), dtype=int)
macierz[1:, 1] = 1
print("\nB \n", macierz)

macierz = np.zeros((3,3), dtype=int)
macierz[1:, :] = 1
print("\nB \n", macierz)

macierz = np.zeros((3,3), dtype=int)
macierz[:2, ::2] = 1
print("\nD \n", macierz)

macierz = np.zeros((3,3), dtype=int)
macierz[1:, 1:] = 1
print("\nE \n", macierz)