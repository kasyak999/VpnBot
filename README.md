# О проекте
VPN-сервис с автоматической выдачей доступа через Telegram-бота.

Проект позволяет пользователям быстро и удобно получить VPN-доступ без сложных настроек. Вся работа происходит через Telegram-бот: регистрация, получение конфигурации, управление доступом и проверка срока действия.

После оплаты или активации пробного периода пользователь автоматически получает уникальные VPN-настройки, которые можно использовать на любых устройствах, поддерживающих WireGuard.

- Возможности
    - 🔐 Автоматическая выдача VPN-доступа
    - ⚡ Быстрая генерация конфигураций WireGuard
    - 📅 Контроль срока действия подписки
    - 👤 Привязка VPN к Telegram-пользователю
    - 🧹 Автоматическое удаление истёкших подключений
- Особенности
    - Полная автоматизация процесса выдачи VPN
    - Интеграция с системой оплаты
    - Централизованное управление пользователями
    - Масштабируемая архитектура (FastAPI + Celery + PostgreSQL)
    - Синхронизация конфигурации WireGuard в реальном времени
- Для кого проект
    - Для пользователей, которым нужен простой VPN без настройки
    - Для администраторов Telegram-сервисов
    - Для автоматизации платного доступа к VPN


## Стек технологий
Проект использует следующие основные компоненты:

Язык
- Python 3.13.7

Backend
- FastAPI — высокопроизводительный backend-фреймворк
- PostgreSQL — основная реляционная база данных
- Redis — in-memory хранилище, используется как брокер сообщений
- Celery — асинхронные фоновые задачи
- SQLAdmin — административная панель на основе SQLAlchemy

Инфраструктура
- Docker / Docker Compose — контейнеризация и оркестрация сервисов

## Установка и запуск
1. Создать файл `.env` с переменными
    ```
    POSTGRES_USER=имя_пользователя_базы_данных
    POSTGRES_PASSWORD=пароль
    POSTGRES_DB=название_базы_данных
    POSTGRES_PORT=5433
    SECRET=секретное_слово
    TOKEN_BOT=токен_бота
    PUBLICKEY=публичный_ключ_сервера
    SERVER_PUBLIC_IP=ip_сервера
    ```
2. Запустить докер файл [docker-compose.production.yml](docker-compose.production.yml) командой:
    ```
    sudo docker compose -f docker-compose.production.yml up --build 
    ```

## Сборка
- Пересобрать бота телеграмм
    ```
    sudo docker build -t kasyak999/vpnbot_bot_telegramm .
    sudo docker push kasyak999/vpnbot_bot_telegramm
    ```

- Пересобрать ngnix
    ```
    sudo docker build -t kasyak999/vpnbot_nginx .
    sudo docker push kasyak999/vpnbot_nginx
    ```

- Пересобрать redis
    ```
    sudo docker build -t kasyak999/vpnbot_redis .
    sudo docker push kasyak999/vpnbot_redis
    ```

- Пересобрать backend
    ```
    sudo docker build -t kasyak999/vpnbot_backend .
    sudo docker push kasyak999/vpnbot_backend
    ```