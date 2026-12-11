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
| GHCR | Публикация и скачивание образа в CI успешны; анонимное скачивание не проверено |
| Prometheus и Grafana | Конфигурация и дашборд, интеграционный запуск успешен; визуальный скриншот требуется |
| Нагрузка | [Отчёт Locust](reports/load-test.md): 1881 запрос, 0 ошибок, 31.58 RPS, среднее около 2 мс |
| Kubernetes | [Расширенный CI](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/48812992405): две реплики, rollout и проверка версии |
| Безопасность | Trivy и pip-audit выполнены в отчётном режиме; отсутствие уязвимостей не подтверждено |
| Логи и оповещения | Loki, Alloy, Alertmanager: проверки получения логов, срабатывания оповещения и восстановления успешны |
| Ansible | Playbook добавлен, отдельное выполнение не проверено |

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

Каталог синтетический, восемь композиций, без базы данных. Kubernetes демонстрирует rollout повторно тегированного образа и изменение APP_VERSION. Сканирование безопасности не блокирует публикацию по найденным CVE. Alertmanager не отправляет внешние уведомления. Необходимо проверить публичность GHCR, отдельно запустить Ansible и сохранить реальные скриншоты Grafana и настроек секретов без раскрытия значений. Артефакты GitHub Actions имеют ограниченный срок хранения.
