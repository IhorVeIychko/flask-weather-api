# 🌤 Telegram Weather Bot

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Telegram API](https://img.shields.io/badge/Telegram-Bot_API-blue)
![OpenWeatherMap](https://img.shields.io/badge/API-OpenWeatherMap-orange)

Цей проект — це Telegram-бот, який дозволяє дізнатися поточну температуру у вибраних містах України (Київ, Одеса, Львів). Бот використовує **OpenWeatherMap API** для отримання метеорологічних даних та бібліотеку **Telebot** для взаємодії з користувачем.

---

## 🚀 Функціонал

* **Інтуїтивний інтерфейс:** Використання Inline-клавіатури (кнопки під повідомленням) для вибору міста.
* **API інтеграція:** Отримання даних про погоду в реальному часі у форматі JSON.
* **Конвертація даних:** Автоматичний перерахунок температури з Кельвінів (стандарт API) у градуси Цельсія.
* **Обробка запитів:** Миттєва відповідь на натискання кнопок (Callback Query Handler).

---

## 🛠 Технології

* **Python 3** — основна мова.
* **pyTelegramBotAPI (telebot)** — для створення бота.
* **Requests** — для виконання HTTP-запитів до погодного сервера.
* **OpenWeatherMap API** — джерело даних про погоду.

---

## ⚙️ Встановлення та запуск

1.  **Клонуйте репозиторій:**
    ```bash
    git clone [https://github.com/your-username/weather-bot.git](https://github.com/your-username/weather-bot.git)
    cd weather-bot
    ```

2.  **Встановіть залежності:**
    ```bash
    pip install pyTelegramBotAPI requests
    ```

3.  **Налаштування:**
    Відкрийте файл `main.py` і вставте свої ключі (або використовуйте змінні оточення):
    ```python
    token = "ВАШ_TELEGRAM_TOKEN"
    weather_API = "ВАШ_OPENWEATHER_API_KEY"
    ```

4.  **Запуск:**
    ```bash
    python main.py
    ```

---

## 📖 Приклад коду

Основна логіка отримання погоди та конвертації температури:

```python
def get_weather(city):
    url = f"[https://api.openweathermap.org/data/2.5/weather?q=](https://api.openweathermap.org/data/2.5/weather?q=){city}&appid={weather_API}"
    response = requests.get(url).json()
    # Конвертація з Кельвінів у Цельсії
    temperature = int(response['main']['temp']) - 273.15
    return round(temperature, 2)
