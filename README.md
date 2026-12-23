# Задание №3

Веб-приложение на Django.

## Возможности
- Ввод имени пользователя.
- Сохранение имени в SQLite.
- Персонализированное приветствие.
- Обработка пустого поля.
- CSRF-защита.

## Запуск

pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver

Открыть http://127.0.0.1:8000
