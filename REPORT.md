# Отчёт DevOps

Репозиторий: https://github.com/h11s4am1r-hub/devops-musical-recommendations

| Требование | Доказательство / состояние |
|---|---|
| Публичный Git | Ссылка выше |
| Секреты | [.gitignore](.gitignore); скриншот Settings → Secrets ещё требуется |
| Документация | [README](README.md) |
| REST API | [app.py](app.py), команды curl в README |
| CI | [Actions](https://github.com/h11s4am1r-hub/devops-musical-recommendations/actions), результаты требуют проверки |
| Статический анализ | [pyproject.toml](pyproject.toml) |
| Docker Compose | [docker-compose.yml](docker-compose.yml), запуск требует проверки |
| Версионирование | Docker image 1.0.0; публикация требует проверки |
| Мониторинг | [Prometheus](prometheus.yml), [Grafana](grafana/dashboards/music.json); скриншот ещё требуется |
| Нагрузочное тестирование | [Locust](load/locustfile.py); реальные результаты ещё не получены |

Не подменять реальные результаты тестов и скриншоты вымышленными. После запуска добавить число запросов, RPS, p95, процент ошибок и ссылки на отчёты.
