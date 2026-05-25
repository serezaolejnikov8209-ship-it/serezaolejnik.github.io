from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # Данные о музеях
    museums = {
        "Музей русского искусства": {
            "location": (55.7505, 37.6173),
            "address": "Москва, ул. Пушкинская, 1",
            "hours": "10:00-18:00",
            "price": "300 Р.",
            "website": "http://museum.ru/"
        },
        "Музей космонавтики": {
            "location": (55.7792, 37.6295),
            "address": "Москва, проспект Мира, 111",
            "hours": "10:00-19:00",
            "price": "500 Р.",
            "website": "http://www.kosmo-museum.ru/"
        }
    }
    return render_template('index.html', museums=museums)  # Исправленный уровень отступа

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
