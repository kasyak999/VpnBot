from celery import shared_task


# FILENAME = '/peer_configs/wg0.conf'  # Путь к WireGuard
FILENAME = 'qwe.txt'



@shared_task(name='new_task')
def new_task():
    """новая задача."""
    print('новая задача')
    return "новая задача -- ok"


@shared_task(name='add_peer_block')
def add_peer_block(comment, publickey, ip):
    """ Добавляет новый блок [Peer] в файл."""
    peer_block = (
        f'# {comment}\n'
        f'PublicKey = {publickey}\n'
        f'AllowedIPs = {ip}/32\n')
    with open(FILENAME, 'a', encoding='utf-8') as f:
        f.write('\n[Peer]\n' + peer_block)
    return f'Блок [Peer] с комментарием "{comment}" добавлен.'


@shared_task(name='delete_peer_block')
def delete_peer_block(comment):
    """ Удаляет блок [Peer], который содержит указанный комментарий."""
    with open(FILENAME, 'r', encoding='utf-8') as f:
        content = f.read()
    blocks = content.split('[Peer]')
    # Фильтруем блоки, исключая тот, который содержит комментарий
    filtered_blocks = [
        block for block in blocks if '# ' + comment not in block]
    new_content = '[Peer]'.join(filtered_blocks)
    with open(FILENAME, 'w', encoding='utf-8') as f:
        f.write(new_content)
    return f'Блок [Peer] с комментарием "{comment}" удалён.'
