Аттестация PRO
Веб-приложение для организации ежемесячной аттестации обучающихся.

Возможности
Авторизация преподавателя; учёт обучающихся и дисциплин; создание аттестаций по месяцу/году; журнал оценок 2–5; статистика и список обучающихся со средним баллом ниже 3; REST API; Django Admin.

Стек
Python 3.12, Django 5, Django REST Framework, PostgreSQL 16, Docker Compose, Bootstrap 5.

Запуск
Требуется Docker Desktop / Docker Engine.
```bash
docker compose up --build
```
Открыть http://localhost:8000. Создать пользователя:
```bash
docker compose exec web python manage.py createsuperuser
```
Войти созданным пользователем. Админка: http://localhost:8000/admin/.
Остановка: `docker compose down`. Удаление БД: `docker compose down -v`.

API
Все API-маршруты требуют Basic Auth или сессионной авторизации.
- GET/POST `/api/students/`, GET/PUT/PATCH/DELETE `/api/students/{id}/`
- Аналогично `/api/subjects/`, `/api/assessments/`, `/api/grades/`
Пример студента: `{"full_name":"Иванов Иван","group_name":"4ИСП-1","email":"ivanov@example.com","is_active":true}`.

Тестирование
`docker compose exec web python manage.py test`
Коллекция: `postman/Attestation_PRO.postman_collection.json`. В Postman укажите переменные baseUrl, username, password. Выполняйте запросы последовательно: Subject → Student → Assessment → Grade.

Структура
`config/` настройки; `attestation/` модели, API, формы, тесты; `templates/` интерфейс; `postman/` коллекция; `docs/` архитектура и тест-план.

GitHub
Создать Public repository и выполнить:
```bash
git init
git add .
git commit -m "Initial project: Attestation PRO"
git branch -M main
git remote add origin https://github.com/<YOUR-LOGIN>/attestation-pro.git
git push -u origin main
```

