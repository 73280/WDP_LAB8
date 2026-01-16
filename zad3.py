import matplotlib.pyplot as plt
x = [0, 1, 2, 3, 4, 5, 6, 7, 8]
y = [0, 10, 20, 30, 40, 45, 50, 50, 50]
plt.title('Stosunek prędkości pojazdu do czasu')
plt.xlabel('Czas [s]')
plt.ylabel('Prędkość chwilowa [km/h]')
plt.grid(True)
plt.scatter(x, y)
plt.show()