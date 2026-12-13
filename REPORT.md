# Отчёт DevOps — Music Recommendations API

Репозиторий: https://github.com/h11s4am1r-hub/devops-musical-recommendations

| Компонент | Результат и доказательство |
|---|---|
| Git | Публичный репозиторий, feature-ветки, [PR #1](https://github.com/h11s4am1r-hub/devops-musical-recommendations/pull/1) и [PR #2](https://github.com/h11s4am1r-hub/devops-musical-recommendations/pull/2) |
| Секреты | Локальный `.env` исключён через [.gitignore](.gitignore). На [скриншоте GitHub Actions Secrets](reports/evidence/github-actions-secrets.webp) пользовательские секреты репозитория и окружения отсутствуют. Для публикации образа [CI использует `GITHUB_TOKEN`](.github/workflows/ci.yml). |
| Запуск и REST API | [Команды запуска и два ожидаемых HTTP-ответа](README.md#запуск), [скриншот Swagger](reports/evidence/swagger.webp) |
| CI и Ruff | [Успешный запуск #10](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49000638732), [конфигурация Ruff](pyproject.toml) |
| Pytest | 6 тестов прошли в [запуске #10](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49000638732/job/150716292694) |
| Отрицательный тест | [Запуск #4](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/48809365313): quality failed, integration и publish skipped |
| Docker Compose | [Конфигурация](docker-compose.yml), [локальный запуск](reports/evidence/docker-compose.webp), [интеграционная проверка в CI](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49000638732/job/150716369043) |
| GHCR | Образ публикуется с тегами `latest` и `sha-<commit>`. [Пакет GHCR](https://github.com/h11s4am1r-hub/devops-musical-recommendations/pkgs/container/devops-musical-recommendations), [подтверждение публичности пакета](reports/evidence/ghcr-public.webp), [успешный локальный `docker pull`](reports/evidence/ghcr-pull.webp). Публикация и проверка `/health` после запуска опубликованного образа прошли в [запуске #10](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49000638732/job/150716978060). |
| Prometheus и Grafana | [Конфигурация Prometheus](prometheus.yml), [цель UP 1/1](reports/evidence/prometheus-targets.webp), [конфигурация дашборда](grafana/dashboards/music.json), [Grafana под нагрузкой](reports/evidence/grafana-under-load.webp). После 500 тестовых запросов счётчик показал 501 рекомендацию, пик составил около 8 запросов/с, P95 — около 4,7 мс, HTTP-ошибок на графике не было. |
| Нагрузка | [Сценарий Locust](load/locustfile.py), [отчёт с результатами](reports/load-test.md) — 1881 запрос, 0 ошибок, 31,58 запроса/с, среднее время ответа около 2 мс. |
| Kubernetes | [Расширенный CI](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/48812992405): две реплики, rollout и проверка версии |
| Безопасность | Trivy и pip-audit выполнены в отчётном режиме; отсутствие уязвимостей не подтверждено |
| Логи и оповещения | В [расширенном запуске #5](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49000443989) прошли проверки получения логов, оповещения и восстановления. В [запуске #6](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49000638720) проверка Loki завершилась ошибкой из-за пустого результата запроса. |
| Ansible | Дополнительный компонент: playbook добавлен, отдельное выполнение не проверено |

## Демонстрация на защите

1. Показать историю коммитов и оба Pull Request.
2. Открыть успешный CI и намеренно проваленный запуск #4.
3. Выполнить docker compose up -d --build и открыть http://localhost:8000/docs.
4. Вызвать /recommendations/1 и /health.
5. Открыть Grafana на http://localhost:3000 и запустить нагрузку по README.
6. Показать отчёт Locust и артефакты CI.
7. Показать расширенный CI и команды из [docs/extensions.md](docs/extensions.md).

## Ограничения

Каталог синтетический, восемь композиций, без базы данных. Kubernetes демонстрирует rollout повторно тегированного образа и изменение `APP_VERSION`. Сканирование безопасности работает в отчётном режиме. Alertmanager настроен на локальную демонстрацию. Отдельный анонимный `docker pull` не проверен. Артефакты GitHub Actions имеют ограниченный срок хранения.
