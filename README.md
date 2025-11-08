# Incident API Service

Маленький сервис для учёта инцидентов (создание, список, обновление статуса, история).

## Стек

- Django 5.2.8
- Django REST Framework
- PostgreSQL

---

## Установка

1. Клонируем репозиторий:

```bash
git clone <REPO_URL>
cd <REPO_FOLDER>
```

2. Создаем виртуальное окружение:

```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows
```

3. Устанавливаем зависимости:

```bash
pip install -r requirements.txt
```

4. Настройка базы данных:

В `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'incident_db',
        'USER': 'postgres',
        'PASSWORD': 'ваш_пароль',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

5. Миграции:

```bash
python manage.py makemigrations
python manage.py migrate
```


6. Запуск сервера:

```bash
python manage.py runserver
```

---

## Эндпоинты API

| Действие           | URL                                  | Метод | Описание                                                                     |
|--------------------|--------------------------------------|-------|------------------------------------------------------------------------------|
| Список инцидентов  | `/api/incidents/`                    | GET   | Можно фильтровать по `status`: `/api/incidents/?status=new`                  |
| Создание инцидента | `/api/incidents/create/`             | POST  | Body JSON: `{"description": "Текст", "status": "new", "source": "operator"}` |
| Обновление статуса | `/api/incidents/<id>/update-status/` | PATCH | Body JSON: `{"status": "resolved"}`, отсутствие элемента вернёт 404          |         
| История статусов   | `/api/incidents/<id>/history/`       | GET   | Возвращает список изменений статусов                                         |

---

## Статусы

- `new` — новый
- `in_progress` — в работе
- `resolved` — решён
- `closed` — закрыт

---

## Источники

- `operator` — оператор
- `monitoring` — система мониторинга
- `partner` — сторонний партнёр

---

## Примеры curl запросов

Создание инцидента:

```bash
curl -X POST http://127.0.0.1:8000/api/incidents/create/ \
-H "Content-Type: application/json" \
-d '{"description":"Самокат не в сети","status":"new","source":"operator"}'
```

Обновление статуса:

```bash
curl -X PATCH http://127.0.0.1:8000/api/incidents/1/update-status/ \
-H "Content-Type: application/json" \
-d '{"status":"resolved"}'
```

Получение списка:

```bash
curl http://127.0.0.1:8000/api/incidents/
```

Получение истории статусов по инциденту:

```bash
curl http://127.0.0.1:8000/api/incidents/1/history/
```

---



## От себя

Статусы и источники ограничены списком выше, есть проверка на соответствие.

Была также добавлена таблица аудита изменения статусов, создается с названием main_incidentstatushistory, можно посмотреть через pgadmin или по запросу выше

Тестирование проводилось через Postman