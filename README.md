# Music Recommendations API

Учебный проект DevOps. REST API рекомендует похожие композиции по косинусному сходству нормализованных аудиопризнаков. Каталог из 8 вымышленных композиций встроен в приложение; внешние API, база данных и обучение модели не нужны.

## Запуск

Требуется Docker с Compose v2.

```sh
docker compose up -d --build
docker compose ps
curl http://localhost:8000/health
curl http://localhost:8000/tracks
curl "http://localhost:8000/recommendations/1?limit=3"
```

`GET /health` возвращает HTTP 200 и версию приложения. При запуске с настройками по умолчанию ответ выглядит так.

```json
{"status":"ok","version":"1.0.0"}
```

`GET /recommendations/1?limit=3` возвращает HTTP 200 и три рекомендации в порядке убывания сходства.

```json
[
  {"id": 3, "title": "Midnight Pulse", "score": 0.9958419056138641},
  {"id": 5, "title": "City Lights", "score": 0.9859128304529691},
  {"id": 7, "title": "Solar Flare", "score": 0.9853744369202119}
]
```

Swagger: http://localhost:8000/docs. Prometheus: http://localhost:9090/targets. Grafana: http://localhost:3000 (локальные демонстрационные учётные данные admin/admin; можно задать GRAFANA_PASSWORD в локальном .env до первого запуска). Дашборд Music API monitoring загружается автоматически. Порты привязаны к localhost.

## Проверки

```sh
python -m pip install -r requirements-dev.txt
ruff check .
python -m pytest -q
```

## Нагрузка

Используется Locust как аналог JMeter. Запускать только против собственного локального сервиса.

```sh
python -m pip install locust==2.34.0
locust -f load/locustfile.py --headless -u 10 -r 2 -t 60s --host http://localhost:8000 --csv load/result --html load/result.html
```

Сценарий: 10 пользователей, 2 новых пользователя/с, 60 секунд, паузы 0.1–0.5 с. Сохраните CSV и HTML, сравните p95 и ошибки с Grafana.

## Архитектура

GitHub Actions → Ruff + pytest → Docker image → GHCR → Docker Compose. Prometheus опрашивает /metrics, Grafana визуализирует показатели. Locust создаёт HTTP-нагрузку.

Остановка: `docker compose down`. Для удаления данных мониторинга: `docker compose down -v`.

Состояние проверок и доказательства: [REPORT.md](REPORT.md).
