# Журнал рев'ю

## ЛР3

- https://github.com/LyahovchukSergiy/engineering-culture-2026-template/pull/3
  Запасний PR курсу (у першого призначеного одногрупника не було відкритого PR на момент рев'ю): знайшла помилку зі зрізом `items[offset:limit]` при `offset > 0`, відсутність валідації параметрів та відсутність тесту на `offset > 0`.
- https://github.com/nastasiKl/engineering-culture-2026-klymenko/pull/16
  Запропонувала замінити позиційний кортеж у `CUSTOMER_DISCOUNTS` на `NamedTuple`/`dataclass`, винести `0` у константу `FREE_DELIVERY_COST` та додати docstring до `calculate_order_total`.
