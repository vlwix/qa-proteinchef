# Test Report — ProteinChef MVP

**Дата:** 2026-07-12  
**Версия:** ProteinChef 1.0.0  
**Тестировщик:** Владислава  
**Окружение:** Linux (Omarchy), Python 3.14, pytest 9.1.1

---

## Итог

| Метрика | Значение |
|---------|---------|
| Всего тестов | 73 |
| Прошло | 51 |
| Упало | 22 |
| Пропущено | 0 |
| Покрытие кода | 79% |
| Найдено багов | 16 |

> Все падения — намеренные баги приложения, а не ошибки тестов. Тесты корректно их фиксируют.

---

## Результаты по модулям

| Файл | Тестов | Прошло | Упало |
|------|--------|--------|-------|
| test_nutrition.py | 9 | 8 | 1 |
| test_validators.py | 13 | 7 | 6 |
| test_search.py | 11 | 5 | 6 |
| test_recipes_api.py | 13 | 9 | 4 |
| test_recipes_db.py | 8 | 6 | 2 |
| test_integration_crud.py | 5 | 3 | 2 |
| test_fixture.py | 4 | 3 | 1 |
| test_external_nutrition.py | 3 | 3 | 0 |
| test_performance.py | 4 | 4 | 0 |

---

## Smoke-тесты

```
pytest -m smoke
5 passed, 68 deselected
```

Все критические проверки прошли — сервер отвечает, БД доступна, базовые операции работают.

---

## Покрытие кода

```
app/services/__init__.py               100%
app/services/search.py                  94%
app/services/validators.py              76%
app/services/external_nutrition.py      67%
app/services/nutrition.py               57%
──────────────────────────────────────────
TOTAL                                   79%
```

---

## Критические баги

| ID | Описание | Severity |
|----|----------|----------|
| BUG-08 | `calculate_total_protein` делит вместо умножения | Critical |
| BUG-02 | PUT /recipes перезаписывает незатронутые поля null-ом | Critical |
| BUG-03 | Пагинация пропускает первый рецепт при offset=0 | High |
| BUG-05 | Отрицательный белок проходит валидацию | High |
| BUG-06 | Пустой title проходит валидацию | High |
| BUG-12 | Дублирование рецепта не копирует ингредиенты | High |
| BUG-15 | avg_protein в stats считается неверно | High |

Полный список: [BUG_LOG.md](BUG_LOG.md)

---

## Ручное тестирование

- Postman: проверены все эндпоинты GET, POST, PUT, DELETE
- Мобильный браузер (Safari, iPhone): страница читается без zoom, layout корректен в landscape
- Usability Swagger `/docs`: 2 OK / 6 Needs improvement
- Usability главная страница: 2 OK / 5 Needs improvement / 1 Bug

---

## Вывод

Приложение выполняет основные функции — создание, чтение, обновление и удаление рецептов. Однако **7 багов высокого и критического уровня** делают MVP нестабильным для продакшена. Рекомендуется исправить критические баги BUG-08 и BUG-02 перед релизом.
