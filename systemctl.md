1. создать файл
sudo nano /etc/systemd/system/wg-update.service
```
[Unit]
Description=Синхронизировать конфигурацию WireGuard после изменения конфигурации
After=network.target

[Service]
Type=oneshot
ExecStart=/bin/bash -c '/usr/bin/wg-quick strip wg0 | /usr/bin/wg syncconf wg0 /dev/stdin'
```
2. 
sudo nano /etc/systemd/system/wg-update.path

```
[Unit]
Description=Мониторинг конфигурации WireGuard

[Path]
PathModified=/etc/wireguard/wg0.conf

[Install]
WantedBy=multi-user.target
```

3. Перезагружаем конфигурацию systemd, чтобы он увидел новые файлы

sudo systemctl daemon-reload

4. Активируем и запускаем мониторинг файла

sudo systemctl enable --now wg-update.path

5. Проверяем, как это работает
sudo systemctl status wg-update.path
