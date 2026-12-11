# Дополнительные возможности

## Kubernetes (kind)
```sh
docker build -t music-recommendations:1.0.0 .
kind create cluster --name music
kind load docker-image music-recommendations:1.0.0 --name music
kubectl apply -f k8s/music.yml
kubectl rollout status deployment/music-api
kubectl port-forward service/music-api 8000:8000
```
Для демонстрации обновления в другом терминале: kubectl set env deployment/music-api APP_VERSION=1.0.1; kubectl rollout status deployment/music-api. Это обновление конфигурации, не новая сборка образа.

## Мониторинг и логи
```sh
docker compose -f docker-compose.yml -f compose.extensions.yml up -d --build
curl http://localhost:8000/health
```
Grafana Explore → Loki → {service="music-api"}. Alertmanager: http://localhost:9093. Остановить API командой docker compose -f docker-compose.yml -f compose.extensions.yml stop api, подождать 30 секунд и проверить активное оповещение, затем запустить API обратно. Получатель local сохраняет демонстрацию в интерфейсе Alertmanager, внешняя доставка не настроена. Alloy использует Docker socket; запускать только в доверенном локальном окружении, read-only mount не ограничивает возможности Docker API.

## Ansible
На Linux/WSL с Docker Compose: pip install ansible; ansible-galaxy collection install community.docker; ansible-playbook ansible/deploy.yml. Повторный запуск проверяет состояние окружения. Docker должен быть установлен заранее.

## Безопасность
Дополнительный CI сохраняет результаты pip-audit и Trivy. Найденные уязвимости требуют анализа; отчётный режим не означает отсутствие уязвимостей.
