# Отчёт по проекту DevOps — Music Recommendations API

REST-сервис на FastAPI подбирает похожие композиции из каталога с 15 треками. Результаты ниже относятся к [сборке 66774ba](https://github.com/h11s4am1r-hub/devops-musical-recommendations/commit/66774bacd4802ce5fdd8276e9ae11713a29e67e2) от 15 декабря 2026 года.

## Обязательные требования

| № | Требование | Результат и подтверждение |
|---:|---|---|
| 1 | Публичный Git-репозиторий | [Репозиторий](https://github.com/h11s4am1r-hub/devops-musical-recommendations), [исходный код](app.py), [история коммитов](https://github.com/h11s4am1r-hub/devops-musical-recommendations/commits/main/). Разработка в отдельных ветках отражена в [PR №1](https://github.com/h11s4am1r-hub/devops-musical-recommendations/pull/1) и [PR №2](https://github.com/h11s4am1r-hub/devops-musical-recommendations/pull/2). |
| 2 | Отсутствие секретов | Поиск по истории 24 коммитов до `bdcb1af` не выявил приватных ключей и токенов по типовым шаблонам. Локальный `.env` исключён через [.gitignore](.gitignore). Для публикации используется [встроенный GITHUB_TOKEN](.github/workflows/ci.yml#L76). [Скриншот Settings → Secrets](reports/evidence/github-actions-secrets.webp). |
| 3 | Инструкция по запуску | В [README](README.md#запуск) указаны команды запуска и проверки состояния контейнеров. |
| 4 | Два HTTP-эндпоинта | `GET /health` и `GET /recommendations/15?limit=3` вернули HTTP 200. [Команды curl и ожидаемые ответы](README.md#запросы-к-api), [ответ Swagger UI](reports/evidence/swagger.webp). |
| 5 | CI при push и Pull Request в main | [GitHub Actions](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions) запускает [workflow](.github/workflows/ci.yml) при обоих событиях. Успешные проверки при [push](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49615710790) и в [Pull Request](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/48812992180). |
| 6 | Статический анализ | Ruff завершил проверку без замечаний. [Конфигурация](pyproject.toml), [журнал quality](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49615710790/job/152796942225). |
| 7 | Запуск одной командой | [Dockerfile](Dockerfile) и [docker-compose.yml](docker-compose.yml) задают сборку API и запуск трёх сервисов. [Команды запуска](README.md#запуск), [проверка в CI](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49615710790/job/152797160260). |
| 8 | Версионирование и публикация | [Пакет и теги в GHCR](https://github.com/h11s4am1r-hub/devops-musical-recommendations/pkgs/container/devops-musical-recommendations). Образ получает `latest` и `sha-<хеш коммита>`. [Скачивание и проверка опубликованной сборки](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49615710790/job/152798447474). |
| 9 | Prometheus и Grafana | [prometheus.yml](prometheus.yml), [папка дашбордов](grafana/dashboards/), [цель UP](reports/evidence/prometheus-targets.webp), [скриншот Grafana](reports/evidence/grafana-under-load.webp). [Как открыть дашборд локально](README.md#мониторинг). |
| 10 | Нагрузочное тестирование | [Сценарий Locust](load/locustfile.py), [таблица результатов](#нагрузка-и-мониторинг), [условия тестирования и анализ](reports/load-test.md), [данные по маршрутам](reports/locust-summary.csv). |

## Сборка и тесты

В [запуске №12](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49615710790) прошли все [семь тестов](tests/test_api.py). Для каждого из 15 ID при максимальном лимите API вернул ровно 14 других треков. Затем CI поднял API, Prometheus и Grafana через Docker Compose. В отдельном прогоне Locust на GitHub Actions с 10 пользователями сервис обработал 1 923 запроса без ошибок.

[Результаты pytest в формате JUnit](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49615710790/artifacts/16914763762) · [Отчёт Locust и журналы Compose](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49615710790/artifacts/16915882191)

После публикации CI скачал образ по тегу коммита, запустил контейнер и получил от `/health` статус `ok`. Для запуска этой же сборки на порту 8001 используйте

```sh
docker pull ghcr.io/h11s4am1r-hub/devops-musical-recommendations:sha-66774bacd4802ce5fdd8276e9ae11713a29e67e2
docker run --rm -p 127.0.0.1:8001:8000 ghcr.io/h11s4am1r-hub/devops-musical-recommendations:sha-66774bacd4802ce5fdd8276e9ae11713a29e67e2
```

В другом терминале выполните `curl http://localhost:8001/health`. Для остановки контейнера нажмите Ctrl+C в первом терминале.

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

## Диагностика

Если API не отвечает, проверьте состояние контейнеров командой `docker compose ps` и журнал приложения командой `docker compose logs api`. При ошибке привязки порта освободите занятый порт 8000, 9090 или 3000 и повторите запуск.

Если графики пусты, проверьте статус `music-api` в [Prometheus](http://localhost:9090/targets). При статусе `UP` запустите [нагрузочный тест](README.md#тесты) и дождитесь нескольких опросов. Если цель недоступна, проверьте ответ `curl http://localhost:8000/metrics` и адрес `api:8000` в конфигурации Prometheus.

## Дополнительные проверки

В [расширенном запуске №8](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions/runs/49615710953) кластер kind запустил две реплики API. При обновлении тот же образ получил новый тег, а `APP_VERSION` изменилась на `1.0.1`. Проверка мониторинга получила записи из Loki, остановила API, дождалась оповещения `MusicApiDown` и проверила `/health` после запуска сервиса.

Trivy и pip-audit сохраняют результаты в `security-reports`. Найденные уязвимости не блокируют сборку. [Команды для Kubernetes, Loki и Alertmanager](docs/extensions.md)
