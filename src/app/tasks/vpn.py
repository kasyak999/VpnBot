import os
from datetime import datetime, timezone

from celery import shared_task
from sqlalchemy import select, delete
from sqlalchemy.orm import Session, selectinload

from app.core.db import sync_engine
from app.models import Vpn
from app.core.config import settings


FILENAME = 'qwe.txt' if settings.debug else '/peer_configs/awg0.conf'
TMP_FILENAME = FILENAME + ".tmp"


@shared_task(name='new_task')
def new_task():
    """новая задача."""
    return "новая задача -- ok"


@shared_task(name='check_vpn_time')
def check_vpn_time():
    """Удаление vpn с истекшим сроком"""
    with Session(sync_engine) as session:
        now = datetime.now(timezone.utc).replace(microsecond=0)
        result = session.execute(delete(Vpn).where(Vpn.expires < now))
        session.commit()

    if result.rowcount > 0:
        new_wg_conf.delay()
        return f'Удалено {result.rowcount} vpn с истекшим сроком'
    return 'Нечего удалять'


@shared_task(name='new_wg_conf')
def new_wg_conf():
    """Создаем новый wg0.conf"""
    with Session(sync_engine) as session:
        result = session.scalars(
            select(Vpn).options(selectinload(Vpn.user))
        ).all()

    with open(FILENAME, 'r', encoding='utf-8') as f:
        content = f.read()
    pear = '\n[Peer]\n'
    blocks = content.split(pear)[:1]

    if result:
        for value in result:
            blocks.append(
                f'{pear}'
                f'# {value.user.telegram_id}\n'
                f'PublicKey = {value.public_key}\n'
                f'AllowedIPs = {str(value.ip)}/32\n'
            )
    with open(TMP_FILENAME, 'w', encoding='utf-8') as f:
        f.write("".join(blocks))
    os.replace(TMP_FILENAME, FILENAME)
    return 'Файл wg0.conf успешно создан'
