# Результаты нагрузочного тестирования

Источник: [GitHub Actions #2](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/48807618823), коммит b8ba1d1bb69ec639797b07afb09c4f1f74e3a726.

Locust: 10 пользователей, скорость запуска 2 пользователя/с, длительность 60 секунд, паузы 0.1–0.5 с. Тест проводился на локальном сервисе внутри GitHub Actions.

| Endpoint | Запросы | Ошибки | Среднее время, мс |
|---|---:|---:|---:|
| /health | 268 | 0 | 2 |
| /recommendations/:id | 1084 | 0 | 2 |
| /tracks | 529 | 0 | 2 |
| Всего | 1881 | 0 | 2 |

Пропускная способность: 31.58 запросов/с. Максимальное время ответа: 17 мс. Все 6 тестов pytest пройдены (1 предупреждение). Этапы quality, integration, publish успешны.

[Артефакт integration-report](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/48807618823/artifacts/16534499181) содержит исходные CSV, HTML и результаты запросов Prometheus. Артефакт имеет ограниченный срок хранения. Результаты взяты из журнала integration, а не сгенерированы искусственно. Нагрузка небольшая и не определяет максимальную производительность.

Образ: ghcr.io/h11s4am1r-hub/devops-musical-recommendations:sha-b8ba1d1bb69ec639797b07afb09c4f1f74e3a726. Публикация, скачивание и HTTP smoke test успешны в CI. Публичный доступ без авторизации отдельно не проверен.
