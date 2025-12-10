Проект: Электронные путевые листы (минимальный рабочий пример)

Технологии:
- Backend: Python + Flask
- БД: PostgreSQL (рекомендовано) или SQLite (по умолчанию для быстрой проверки)
- Frontend: HTML + Bootstrap

Запуск (быстрый тест с SQLite):
1) Создайте виртуальное окружение и активируйте его (PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

2) Откройте http://127.0.0.1:5000

Учетные записи для теста:
- водитель: `driver1` / `pass`
- диспетчер: `dispatcher` / `pass`

Подключение PostgreSQL:
- Установите Postgres и создайте БД и пользователя.
- Экспортируйте переменную окружения `DATABASE_URL`, например:

```powershell
$env:DATABASE_URL = "postgresql+psycopg2://user:password@localhost:5432/yourdb"
python app.py
```

Примечания:
- Это минимальная реализация для старта. Можно добавить валидацию, миграции (alembic), более безопасную аутентификацию и front-end.
