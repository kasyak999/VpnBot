from celery import Celery
# from celery.schedules import crontab
from app.core.config import settings


REDIS_HOST = 'localhost:6380' if settings.DEBUG else 'redis'
BROKER = f'redis://:{settings.postgres_password}@{REDIS_HOST}/0'
celery_app = Celery("Селери", broker=BROKER, backend=BROKER)
celery_app.autodiscover_tasks([
    "app.tasks",       # ищет все задачии в папке app/tasks
])

celery_app.conf.timezone = "Europe/Moscow"
celery_app.conf.enable_utc = False  # важно отключить UTC
