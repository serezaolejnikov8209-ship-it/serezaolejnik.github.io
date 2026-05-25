import matplotlib.pyplot as plt

# Данные о музеях: название, координаты (широта, долгота)
museums = {
    "Музей русского искусства": (55.7505, 37.6173),
    "Музей космонавтики": (55.7792, 37.6295)
}

# Создаем новую фигуру
plt.figure(figsize=(10, 10))

# Рисуем маркеры для каждого музея
for museum, (lat, lon) in museums.items():
    plt.plot(lon, lat, 'o', label=museum)  # 'o' - круглый маркер
    plt.text(lon + 0.001, lat + 0.001, museum, fontsize=9)  # Добавляем название музея

# Настраиваем пределы осей
plt.xlim(37.5, 38)   # Долгота (широкий диапазон)
plt.ylim(55.7, 55.8) # Широта (широкий диапазон)

# Задаем метки осей
plt.title('Музеи Юго-Восточного округа Москвы')
plt.xlabel('Долгота')
plt.ylabel('Широта')
plt.grid(True)
plt.legend()

# Сохраняем карту как PNG-файл в папку static
plt.savefig('static/map.png')  # Убедитесь, что эта папка существует
plt.close()  # Закрываем фигуру