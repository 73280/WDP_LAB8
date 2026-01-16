import matplotlib.pyplot as plt
produkty = ['Chleb', 'Bułki', 'Sok', 'Mleko']
sprzedaz = [15, 25, 10, 6]
plt.pie(sprzedaz, labels=produkty, autopct='%1.f%%', startangle=90,
        colors=['skyblue', 'lightgreen', 'lightcoral', 'gold'])
plt.title('Całkowtia sprzedaż')
plt.show()