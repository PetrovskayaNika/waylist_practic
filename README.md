# Электронные путевые листы (Waybill Management System)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Flask](https://img.shields.io/badge/Flask-2.3%2B-lightgrey)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-✅-4169E1)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3%2B-7952B3)
![License](https://img.shields.io/badge/License-MIT-yellow)

**Веб-приложение для управления электронными путевыми листами с ролевым доступом (водители и диспетчеры). Минимальная рабочая реализация с возможностью расширения.**

## 📋 Оглавление
- [Особенности](#особенности)
- [Архитектура](#архитектура)
- [Быстрый старт](#быстрый-старт)
- [Функциональность](#функциональность)
- [Тестирование](#тестирование)
- [Развертывание](#развертывание)
- [Структура проекта](#структура-проекта)
- [Разработка](#разработка)
- [Будущие улучшения](#будущие-улучшения)

## ✨ Особенности
- 👥 **Ролевая модель**: водители и диспетчеры
- 📝 **Управление путевыми листами**: создание, просмотр, редактирование
- 🔐 **Базовая аутентификация** через логин/пароль
- 🗄️ **Поддержка двух СУБД**: PostgreSQL (продакшен) и SQLite (разработка)
- 🎨 **Готовый интерфейс** на Bootstrap 5
- 🐳 **Docker-поддержка** для легкого развертывания
- 🧪 **Встроенные тесты** для проверки функциональности

## 🏗 Архитектура
Проект использует классическую MVC-архитектуру:
- **Frontend**: HTML + Bootstrap 5 (шаблоны Jinja2)
- **Backend**: Flask (Python) с SQLAlchemy ORM
- **Database**: PostgreSQL/SQLite с моделями SQLAlchemy
- **Authentication**: Session-based аутентификация

## 🚀 Быстрый старт

### Предварительные требования
- Python 3.8+
- Виртуальное окружение (рекомендуется)
- Docker и Docker Compose (опционально)

### Способ 1: Быстрый запуск с SQLite (для тестирования)

```bash
# 1. Клонируйте репозиторий
git clone https://github.com/ваш-username/ваш-репозиторий.git
cd ваш-репозиторий

# 2. Создайте и активируйте виртуальное окружение
# Для Windows (PowerShell):
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Для Linux/Mac:
python -m venv .venv
source .venv/bin/activate

# 3. Установите зависимости
pip install -r requirements.txt

# 4. Запустите приложение
python app.py

```
**Приложение будет доступно по адресу: http://127.0.0.1:5000**

### Способ 2: Запуск через Docker Compose

```bash
# 1. Также, как и в первом способе, клонируйте репозиторий
# 2. Запустите все сервисы одной командой
docker-compose up --build

# Или в фоновом режиме
docker-compose up -d

```
## Учетные записи для теста:

- водитель: `driver1` / `pass`
- диспетчер: `dispatcher` / `pass`

## Функциональность 
**Доступные модули:**

- Аутетификация - вход/выход в систему
- Панель водителя - просмотр своих путевых листов
- Панель диспетчера - управление всеми путевыми листами

## 🐳 Развертывание
**Подключение к PostgreSQL**
```bash
# Установите PostgreSQL и создайте базу данных

# Для Windows (PowerShell):
$env:DATABASE_URL = "postgresql+psycopg2://user:password@localhost:5432/waybill_db"
python app.py

# Для Linux/Mac:
export DATABASE_URL="postgresql+psycopg2://user:password@localhost:5432/waybill_db"
python app.py
```

**Docker развертывание**
```bash
# Сборка образа
docker build -t waybill-app .

# Запуск контейнера
docker run -p 5000:5000 --env-file .env waybill-app
```

## 🧪 Тестирование
**Проект включает тесты проверки фукциональности:**
```bash
# Запуск существующих тестов
python -m pytest test_login.py

# Тестирование HTTP-запросов
python http_test_login.py

# Запуск через Docker
docker-compose run web python -m pytest
```

## 📁 Структура проекта

```bash
waybill-project/
├── app.py                 # Основное Flask приложение
├── database.py            # Настройка подключения к БД
├── models.py              # SQLAlchemy модели (Пользователи, Путевые листы)
├── requirements.txt       # Зависимости Python
├── Dockerfile             # Конфигурация Docker
├── docker-compose.yml     # Оркестрация сервисов (Flask + PostgreSQL)
├── entrypoint.sh          # Скрипт запуска в контейнере
├── .dockerignore          # Исключения для Docker
├── .gitignore             # Исключения для Git
├── test_login.py          # Юнит-тесты аутентификации
├── http_test_login.py     # HTTP-интеграционные тесты
├── show_users.py          # Утилита для отображения пользователей
└── templates/             # HTML шаблоны
    ├── base.html          # Базовый шаблон
    ├── login.html         # Страница входа
    ├── dashboard.html     # Панель управления
    └── waybills.html      # Список путевых листов
```
