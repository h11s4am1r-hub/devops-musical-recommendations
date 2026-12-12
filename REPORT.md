# Отчёт DevOps — Music Recommendations API

Репозиторий: https://github.com/h11s4am1r-hub/devops-musical-recommendations

| Компонент | Результат и доказательство |
|---|---|
| Git | Публичный репозиторий, feature-ветки, PR #1 и #2 |
| REST API | FastAPI, /docs, /health, /tracks, /recommendations/{id} |
| CI и Ruff | [Успешный запуск #7](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/48816540266) |
| Pytest | 6 тестов прошли в [запуске #2](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/48807618823) |
| Отрицательный тест | [Запуск #4](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/48809365313): quality failed, integration и publish skipped |
| Docker Compose | Интеграционный запуск успешен |
| GHCR | Публикация в CI и локальное скачивание latest успешны; [образ GHCR](https://github.com/h11s4am1r-hub/devops-musical-recommendations/pkgs/container/devops-musical-recommendations); публичность подтверждена скриншотом страницы пакета (Public); отдельный анонимный pull не проверен |
| Prometheus и Grafana | Локально подтверждены UP 1/1 и пять панелей Grafana; после 500 тестовых запросов: 501 рекомендация, пик около 8 RPS, P95 около 4,7 мс, 0 HTTP-ошибок на графике |
| Нагрузка | [Отчёт Locust](reports/load-test.md): 1881 запрос, 0 ошибок, 31.58 RPS, среднее около 2 мс |
| Kubernetes | [Расширенный CI](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/48812992405): две реплики, rollout и проверка версии |
| Безопасность | Trivy и pip-audit выполнены в отчётном режиме; отсутствие уязвимостей не подтверждено |
| Логи и оповещения | Loki, Alloy, Alertmanager: проверки получения логов, срабатывания оповещения и восстановления успешны |
| Ansible | Дополнительный компонент: playbook добавлен, отдельное выполнение не проверено |

Финальный расширенный CI в main: [успешный запуск #3](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/48816540286).

## Демонстрация на защите

1. Показать историю коммитов и оба Pull Request.
2. Открыть успешный CI и намеренно проваленный запуск #4.
3. Выполнить docker compose up -d --build и открыть http://localhost:8000/docs.
4. Вызвать /recommendations/1 и /health.
5. Открыть Grafana на http://localhost:3000 и запустить нагрузку по README.
6. Показать отчёт Locust и артефакты CI.
7. Показать расширенный CI и команды из [docs/extensions.md](docs/extensions.md).

## Ограничения и оставшиеся действия

Каталог синтетический, восемь композиций, без базы данных. Kubernetes демонстрирует rollout повторно тегированного образа и изменение APP_VERSION. Сканирование безопасности не блокирует публикацию по найденным CVE. Alertmanager не отправляет внешние уведомления. Скриншоты локальной проверки Grafana, Swagger, Prometheus и скачивания GHCR получены; требуется добавить их в репозиторий ; скриншоты настроек Secrets и публичного пакета GHCR также получены. Пользовательские repository и environment secrets отсутствуют. Отдельный анонимный pull не проверен. Ansible оставлен как необязательное расширение. Артефакты GitHub Actions имеют ограниченный срок хранения.
