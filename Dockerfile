# Пункт 3: ОС Linux, Python версії 3.12 або нижче
# Ми беремо офіційний образ Python 3.12 на базі Debian (slim - це легка версія)
FROM python:3.12-slim

# Встановлюємо робочу директорію, щоб не бути в корені
WORKDIR /app

# Пункт 4: Створити папку (ім'я - прізвище студента)
# Ми створимо її в /app, щоб було зручніше
# Заміни TvoePrizvyshche на своє прізвище
RUN mkdir /app/Vintonyuk

# Пункт 5: Скопіювати програму і встановити модуль
# Спочатку копіюємо requirements.txt
COPY requirements.txt .

# Встановлюємо залежності (googletrans==3.1.0a0)
RUN pip install -r requirements.txt

# Копіюємо наш *новий* скрипт у створену папку
COPY docker_translator_app.py /app/Vintonyuk/

# Вказуємо, що буде виконуватись за замовчуванням
# (Це не обов'язково для завдання, але гарна практика)
CMD ["python", "/app/Vintonyuk/docker_translator_app.py"]