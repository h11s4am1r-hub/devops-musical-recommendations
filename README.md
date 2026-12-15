# Music Recommendations API

Сервис подбирает похожие треки из каталога с 15 вымышленными композициями. Например, для **Night Ferry** он предложит **Last Train East**, **Velvet Static** и **Blue Horizon**.

У каждого трека четыре признака — энергичность, танцевальность, акустичность и темп. При расчёте темп в BPM делится на 250. API сравнивает получившиеся векторы по косинусному сходству и сортирует треки по убыванию `score`. Каталог хранится в [app.py](app.py).

[Отчёт и результаты проверок](REPORT.md)

## Запуск

В корне репозитория выполните команду для Docker Compose v2.

```sh
docker compose up -d --build --wait
```

Если Compose установлен как отдельная программа `docker-compose`, для первого запуска используйте

```sh
docker-compose up -d
```

Проверить состояние контейнеров можно командой `docker compose ps` или `docker-compose ps`. У сервиса `api` должен появиться статус `healthy`.

Compose запускает FastAPI, Prometheus и Grafana. Все три порта доступны только на локальной машине. Запросы к API можно выполнить в браузере через [Swagger UI](http://localhost:8000/docs).

## Запросы к API

Проверить, что сервис запущен, и узнать его версию можно через `/health`.

```sh
curl http://localhost:8000/health
```

По умолчанию сервис отвечает с кодом `200` и версией `1.0.0`.

```json
{"status":"ok","version":"1.0.0"}
```

`GET /tracks` возвращает весь каталог, а `GET /tracks/15` — карточку Night Ferry. Для поиска похожих треков передайте тот же ID в запросе рекомендаций.

```sh
curl "http://localhost:8000/recommendations/15?limit=3"
```

В ответе `200` треки идут от наиболее похожего к наименее похожему.

```json
[
  {"id": 9, "title": "Last Train East", "score": 0.9938041784323001},
  {"id": 10, "title": "Velvet Static", "score": 0.9762703062532598},
  {"id": 6, "title": "Blue Horizon", "score": 0.9696439236638014}
]
```

Параметр `limit` принимает значения от 1 до 20, по умолчанию 3. Сам трек из выдачи исключается, поэтому в ответе будет максимум 14 композиций. Для неизвестного ID сервис возвращает `404`, для некорректного `limit` — `422`.

## Мониторинг

[Prometheus](http://localhost:9090/targets) раз в 5 секунд запрашивает [метрики API](http://localhost:8000/metrics). У цели `music-api` должен быть статус `UP`. В [Grafana](http://localhost:3000/d/music-api/music-api-monitoring) откройте дашборд **Music API monitoring**. При первом входе используйте `admin/admin`. Пароль можно задать до первого запуска через `GRAFANA_PASSWORD` в локальном файле `.env`.

На графиках видны два прогона Locust с 10 и 25 пользователями. Внизу справа показан размер каталога.

![Нагрузка на API и размер каталога в Grafana](reports/evidence/grafana-under-load.webp)

## Тесты

В CI используется Python 3.12. Локально проверки можно запустить в виртуальном окружении с той же версией Python.

```sh
python -m pip install -r requirements-dev.txt
ruff check .
python -m pytest -q
```

Locust отправляет запросы на уже запущенный сервис.

```sh
python -m pip install locust==2.34.0
locust -f load/locustfile.py --headless -u 10 -r 2 -t 60s --host http://127.0.0.1:8000 --html load-10.html
```

Locust запрашивает каталог, карточку трека №15, рекомендации по всем 15 ID и состояние сервиса. Для второго прогона используйте `-u 25 -r 5` и имя файла `load-25.html`. [Результаты обоих прогонов](reports/load-test.md)

## Сборка и публикация

GitHub Actions запускает Ruff и pytest, собирает образ, поднимает сервисы через Compose и проверяет API под нагрузкой. После успешных проверок в `main` образ получает теги `latest` и `sha-<полный хеш коммита>`. Результаты проверок и ссылки на журналы собраны в [REPORT.md](REPORT.md).

Готовый образ можно запустить отдельно на порту 8001.

```sh
docker pull ghcr.io/h11s4am1r-hub/devops-musical-recommendations:latest
docker run --rm -p 127.0.0.1:8001:8000 ghcr.io/h11s4am1r-hub/devops-musical-recommendations:latest
```

Для остановки отдельного контейнера нажмите Ctrl+C. Стек Compose останавливается командой `docker compose down`.
