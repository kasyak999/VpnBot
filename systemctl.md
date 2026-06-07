1. создать файл
sudo nano /etc/systemd/system/awg-update.service
```
[Unit]
Description=AmneziaWG Sync Config On Change
After=network.target

[Service]
Type=oneshot
# syncconf сама поймет, что изменилось в файле, и применит только дельту
ExecStart=/bin/bash -c '/usr/bin/awg-quick strip awg0 | /usr/bin/awg syncconf awg0 /dev/stdin'

[Install]
WantedBy=multi-user.target
```
2. 
sudo nano /etc/systemd/system/awg-update.path

```
[Unit]
Description=Monitor AmneziaWG config file for changes

[Path]
# Следим за изменением (модификацией) файла конфига
UnitChanged=/etc/amnezia/amneziawg/awg0.conf

[Install]
WantedBy=multi-user.target
```

3. Перезагружаем конфигурацию systemd, чтобы он увидел новые файлы

sudo systemctl daemon-reload

4. Активируем и запускаем мониторинг файла

sudo systemctl enable --now awg-update.path

5. Проверяем, как это работает
sudo systemctl status awg-update.path
