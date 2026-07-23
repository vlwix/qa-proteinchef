# Bug Log — ProteinChef

| ID     | Title                                                                        | Severity | Status | Found in Lab |
| ------ | ---------------------------------------------------------------------------- | -------- | ------ | ------------ |
| BUG-01 | POST /recipes возвращает 200 вместо 201                                      | Low      | Open   | API tests    |
| BUG-02 | DELETE всегда возвращает 200, даже если рецепт не найден                     | Medium   | Open   | API tests    |
| BUG-03 | Пагинация: off-by-one, пропускает первый рецепт при offset=0                 | High     | Open   | DB tests     |
| BUG-04 | filter_by_min_protein использует > вместо >=, граничное значение исключается | Medium   | Open   | Unit tests   |
| BUG-05 | validate_protein принимает отрицательные значения                            | High     | Open   | Unit tests   |
| BUG-06 | validate_title принимает пустую строку и пробел                              | High     | Open   | Unit tests   |
| BUG-07 | validate_servings принимает 0 порций                                         | Medium   | Open   | Unit tests   |
| BUG-08 | calculate_total_protein делит вместо умножения                               | Critical | Open   | Unit tests   |
| BUG-09 | filter_by_max_time использует >= вместо >, граничное значение исключается    | Medium   | Open   | Unit tests   |
| BUG-10 | normalize_difficulty регистрозависима, "EASY" отклоняется                    | Low      | Open   | Unit tests   |
| BUG-11 | POST /recipes разрешает дублирование title                                   | Medium   | Open   | API tests    |
| BUG-12 | POST /recipes/{id}/duplicate не копирует ингредиенты                         | High     | Open   | DB tests     |
| BUG-13 | Кнопка «Добавить» активна при пустой форме на главной странице               | Low      | Open   | Usability    |
| BUG-14 | Главная страница не поддерживает тёмную тему                                 | Low      | Open   | Usability    |
| BUG-15 | GET /recipes/stats: avg_protein делит на count-1 вместо count                | High     | Open   | API tests    |
| BUG-16 | PUT /recipes: None значения перезаписывают существующие поля                 | Medium   | Open   | API tests    |
