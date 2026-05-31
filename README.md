# API Automation Framework
## Описание
Проект представляет собой учебный API automation framework, разработанный на Python с использованием pytest и requests.

---
## Стек технологий
- Python 3.x
- PyTest
- Requests
- Allure Report
- JSON Schema
---
## Архитектура проекта
api/ — API клиенты (Users, Posts, Comments)

config — настройка окружения

core/ — инфраструктура

tests/ — логика тестов

utils/ — проверки

conftest.py — конфигурация pytest

pytest.ini — конфигурация pytest

README.md — документация проекта

requirements.txt — список зависимостей

---
## Возможности фреймворка
- REST API тестирование
- Проверка HTTP status codes
- JSON Schema validation
- E2E сценарии
- Allure отчётность
- Маркировка тестов
---
## Примеры тестов
### API tests
- Получение списка пользователей
- Получение постов
- Получение комментариев
### E2E tests
- Поток: пользователь → посты
- Поток: пост → комментарии
---
## Запуск тестов
- pytest - запуск всех тестов
- pytest -v - с подробным выводом
- pytest tests/ - запуск конкретной папки
- pytest tests/test_users.py - запуск конкретного файла
- pytest -m smoke - запуск smoke тестов
- pytest -m e2e - запуск e2e тестов
- pytest --alluredir=allure-results - запуск с allure
- allure serve allure-results - отчет
### Установка зависимостей
```bash
pip install -r requirements.txt