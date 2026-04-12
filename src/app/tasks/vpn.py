import os

from celery import shared_task
from sqlalchemy import select, delete
from app.core.db import sync_engine
from sqlalchemy.orm import Session
from app.models import Vpn
from datetime import datetime, timedelta
from sqlalchemy import func


# FILENAME = '/peer_configs/wg0.conf'  # Путь к WireGuard
FILENAME = 'qwe.txt'
tmp_path = FILENAME + ".tmp"


@shared_task(name='new_task')
def new_task():
    """новая задача."""
    return "новая задача -- ok"


@shared_task(name='check_vpn_time')
def check_vpn_time():
    """Получение ip с истекшим сроком"""
    with Session(sync_engine) as session:
        now = datetime.now().replace(microsecond=0)
        result = session.execute(
            select(Vpn.expires, Vpn.ip).where(Vpn.expires < now))
        ip = [value.ip for value in result]
    delete_peer_block.delay(ip)
    return ip


@shared_task(name='add_peer_block')
def add_peer_block(comment, publickey, ip):
    """ Добавляет новый блок [Peer] в файл."""
    peer_block = (
        f'# {comment}\n'
        f'PublicKey = {publickey}\n'
        f'AllowedIPs = {ip}/32\n')

    with open(FILENAME, 'r', encoding='utf-8') as f:
        content = f.read()

    new_content = content + '\n[Peer]\n' + peer_block

    with open(tmp_path, 'w', encoding='utf-8') as f:
        f.write(new_content)

    os.replace(tmp_path, FILENAME)
    return f'Блок [Peer] с id_telegram "{comment}" добавлен.'


@shared_task(name='delete_peer_block')
def delete_peer_block(ip_vpn: list):
    """ Удаляет блок [Peer], который содержит указанный ip."""
    with open(FILENAME, 'r', encoding='utf-8') as f:
        content = f.read()

    pear = '[Peer]\n'
    blocks = content.split(pear)
    filtered_blocks = blocks[:1]
    start = 1
    ip_delete = []

    while start < len(blocks):
        block = blocks[start].splitlines()
        allowedips = block[2].split(' = ')
        ip = allowedips[1].replace('/32', '')
        if ip not in ip_vpn:
            filtered_blocks.append(blocks[start])
        else:
            ip_delete.append(ip)
        start += 1

    if ip_delete:
        with open(tmp_path, 'w', encoding='utf-8') as f:
            f.write(pear.join(filtered_blocks))

        with Session(sync_engine) as session:
            session.execute(
                delete(Vpn).where(Vpn.ip.in_(ip_delete)))
            session.commit()

        os.replace(tmp_path, FILENAME)

    return f'Блок [Peer] с ip "{ip_vpn}" удалён.'
