# Проверка Music Recommendations API

15 декабря 2026 года проверена [версия 66774ba](https://github.com/h11s4am1r-hub/devops-musical-recommendations/commit/66774bacd4802ce5fdd8276e9ae11713a29e67e2) с 15 треками. Все семь тестов прошли. В двух локальных прогонах Locust сервис обработал 6 664 запроса без ошибок.

[Репозиторий](https://github.com/h11s4am1r-hub/devops-musical-recommendations) · [Запуск через Docker Compose](README.md#запуск) · [История GitHub Actions](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions)

## Сборка и тесты

В [основном запуске №12](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49615710790) прошли три этапа.

| Этап | Результат |
|---|---|
| [Проверка кода](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49615710790/job/152796942225) | [Ruff](pyproject.toml) прошёл без замечаний. [Тесты](tests/test_api.py) проверили доступность API, состав каталога, сортировку рекомендаций, ошибки и метрики. Для каждого ID при максимальном лимите API вернул ровно 14 других треков. |
| [Интеграция](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49615710790/job/152797160260) | CI собрал образ по [Dockerfile](Dockerfile), запустил [Compose](docker-compose.yml), проверил ответы API и Grafana. Отдельный прогон Locust в CI с 10 пользователями дал 1 923 запроса без ошибок. |
| [Публикация](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49615710790/job/152798447474) | CI опубликовал [образ в GHCR](https://github.com/h11s4am1r-hub/devops-musical-recommendations/pkgs/container/devops-musical-recommendations), скачал его по SHA, запустил контейнер и получил от `/health` статус `ok`. |

Для повторного запуска этой сборки можно скачать образ по тегу коммита.

```sh
docker pull ghcr.io/h11s4am1r-hub/devops-musical-recommendations:sha-66774bacd4802ce5fdd8276e9ae11713a29e67e2
```

В [запуске №4](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/48809365313) в набор тестов специально добавили падающую проверку. После ошибки pytest GitHub Actions пропустил интеграцию и публикацию.

## REST API

Для трека №15, Night Ferry, первыми в выдаче идут Last Train East, Velvet Static и Blue Horizon. В README приведены [запросы curl и ожидаемые ответы](README.md#запросы-к-api).

![Ответ Swagger UI на GET /recommendations/15?limit=3](reports/evidence/swagger.webp)

## Нагрузка и мониторинг

[Сценарий Locust](load/locustfile.py) запрашивает рекомендации для всех 15 треков, проверяет размер каталога, читает карточку Night Ferry и вызывает `/health`. На каждый локальный прогон отводилась одна минута.

| Пользователи | Запросы | Ошибки | Запросов/с | Среднее, мс | P95, мс |
|---:|---:|---:|---:|---:|---:|
| [10](reports/evidence/locust-10.png) | 1 912 | 0 | 32,07 | 3,46 | 6 |
| [25](reports/evidence/locust-25.png) | 4 752 | 0 | 79,61 | 3,17 | 6 |

Из 6 664 запросов 3 323 пришлись на рекомендации. Это значение видно на дашборде вместе с размером каталога. [Prometheus](prometheus.yml) опрашивал API каждые 5 секунд. На [странице целей](reports/evidence/prometheus-targets.webp) сервис имеет статус `UP`.

![Grafana во время двух локальных прогонов](reports/evidence/grafana-under-load.webp)

[Конфигурация дашборда](grafana/dashboards/music.json) · [Результаты по маршрутам и условия теста](reports/load-test.md) · [CSV](reports/locust-summary.csv)

## Репозиторий и окружение

Код сервиса и основной CI добавлены в [PR №1](https://github.com/h11s4am1r-hub/devops-musical-recommendations/pull/1), Kubernetes и сбор логов — в [PR №2](https://github.com/h11s4am1r-hub/devops-musical-recommendations/pull/2). Локальный файл `.env` исключён через [.gitignore](.gitignore). Для публикации [workflow](.github/workflows/ci.yml) использует встроенный `GITHUB_TOKEN`. [Настройки GitHub Actions Secrets](reports/evidence/github-actions-secrets.webp)

В [расширенном запуске №8](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49615710953) кластер kind запустил две реплики API. При обновлении тот же образ получил новый тег, а `APP_VERSION` изменилась на `1.0.1`. Проверка мониторинга получила записи из Loki, остановила API, дождалась оповещения `MusicApiDown` и проверила `/health` после запуска сервиса.

Trivy и pip-audit сохраняют результаты в `security-reports`. Найденные уязвимости не блокируют сборку. [Команды для Kubernetes, Loki и Alertmanager](docs/extensions.md)
