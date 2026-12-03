# ReagRP-Launcher

Скачайте `ReagRP Launcher.exe` из раздела Releases. При нажатии «Играть» лаунчер сверяет локальную сборку с манифестом и скачивает изменения.

Чтобы опубликовать обновление, измените файлы в `content/mods` и `content/config`, затем пересоберите манифест:

```powershell
python build_manifest.py content --server macandild0.minerent.io --server-name DILDO
```

Отправьте файлы и манифест одним коммитом в `main`. Для смены игрового сервера поменяйте адрес в команде.
