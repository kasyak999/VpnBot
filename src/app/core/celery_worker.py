from celery import Celery
from datetime import timedelta
from app.core.config import settings


REDIS_HOST = 'localhost:6380' if settings.DEBUG else 'redis'
BROKER = f'redis://:{settings.postgres_password}@{REDIS_HOST}/0'
celery_app = Celery("Селери", broker=BROKER, backend=BROKER)
celery_app.autodiscover_tasks([
    "app.tasks",       # ищет все задачии в папке app/tasks
])

celery_app.conf.enable_utc = True
celery_app.conf.timezone = "UTC"

celery_app.conf.beat_schedule = {
    "vpn_time": {  # уникальное имя задачи в расписании
        "task": "check_vpn_time",  # полное имя задачи
        "schedule": timedelta(minutes=30),  # каждый 1-й интервал минуты
        "args": (),                     # аргументы для задачи
    }
}
