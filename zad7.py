import numpy as np
macierz = np.zeros((5,5), dtype=int)
print(macierz)

macierz[:, ::4] = 1
macierz[::4, :] = 1
print("\n",macierz)

def odwroc(f_macierz):
    return 1 - macierz

print("\n",odwroc(macierz))