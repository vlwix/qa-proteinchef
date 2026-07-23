# ProteinChef QA — Portfolio Project

Учебный проект по тестированию REST API на базе FastAPI. Цель — провести полный цикл QA: от ручного тестирования и составления баг-репортов до автоматизации тестов и анализа покрытия.

---

## Стек

`Python` · `pytest` · `FastAPI` · `SQLite` · `Postman` · `Jira` · `Git`

---

## Что сделано

### Автотесты
- **73 теста** в 9 файлах: unit, integration, performance, mock
- Покрытие кода: **79%** (`app/services/`)
- Фреймворк: `pytest` + `pytest-mock` + `httpx`
- Маркеры: `smoke` (5 тестов) и `regression` (10 тестов)

### Найденные баги
- **16 багов** задокументированы в [BUG_LOG.md](BUG_LOG.md)
- Критические: неверная математика в `calculate_total_protein`, null-перезапись полей при PUT
- Высокие: пагинация пропускает первый рецепт, валидация пропускает отрицательный белок
- 5 подробных баг-репортов в папке [bug_reports/](bug_reports/)

### Ручное тестирование
- Тестирование через Postman и мобильный браузер (Safari на iPhone)
- Usability-аудит Swagger `/docs` по 8 критериям
- Usability-аудит главной страницы по 8 критериям

---

## Результаты финального прогона

```
73 теста · 22 упало · 51 прошло
Падения — намеренные баги приложения, не ошибки тестов
```

| Маркер | Результат |
|--------|-----------|
| smoke | 5/5 passed |
| regression | 8/10 passed |

---

## Структура проекта

```
student/workspace/
├── tests/
│   ├── test_nutrition.py        # unit: расчёт белка
│   ├── test_validators.py       # unit: валидация полей
│   ├── test_search.py           # unit: фильтрация и поиск
│   ├── test_external_nutrition.py # mock: внешний API
│   ├── test_recipes_api.py      # integration: REST API
│   ├── test_recipes_db.py       # integration: база данных
│   ├── test_integration_crud.py # integration: полный CRUD
│   ├── test_fixture.py          # fixture-подход
│   └── test_performance.py      # performance: время ответа
├── bug_reports/                 # баг-репорты
├── BUG_LOG.md                   # сводная таблица багов
└── README.md
```

---

## Запуск тестов

```bash
# установка зависимостей
pip install -r requirements.txt
pip install httpx pytest-mock pytest-cov

# все тесты
cd student/workspace
pytest

# только smoke
pytest -m smoke

# с покрытием
pytest --cov=app.services --cov-report=term-missing
```
