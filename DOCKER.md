# Last_task_TRPO в Docker

Дополнение для учебной демонстрации на Windows 11. Скопируй все файлы архива в Last_task_TRPO рядом с manage.py. Внутреннюю папку L4 оставь без изменений. В папке проекта должны быть board, L4, static, templates, manage.py и requirements.txt.

## Подготовка

1. В PowerShell проверь `wsl --version`. Если WSL ещё не установлен, открой PowerShell от имени администратора, выполни `wsl --install --no-distribution` и перезагрузи компьютер. Для обновления установленного WSL выполни `wsl --update`.
2. Установи [Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/). Выбери WSL 2 и Linux-контейнеры. Открой Docker Desktop, дождись запуска движка. Перезапусти VS Code после установки.
3. В новом терминале VS Code проверь `docker version` (нужны разделы Client и Server) и `docker compose version`. Если Server недоступен, проверь запуск Docker Desktop. Для этого проекта локальную .venv активировать не нужно.

## Сборка и запуск

Из каталога с manage.py выполни по очереди в PowerShell.

```powershell
docker compose config
docker compose up --build -d
docker compose ps
docker compose logs web
```

При первой сборке нужен интернет для скачивания Python и зависимостей. После сообщения о запуске сервера открой [главную](http://127.0.0.1:8080/). Внутри контейнера Django слушает 8000, на компьютере открыт 8080 только на локальном интерфейсе.

Один раз создай отдельного администратора в новой базе.

```powershell
docker compose exec web python manage.py createsuperuser
```

Войди на [страницу заявок](http://127.0.0.1:8080/applications/). Если браузер помнит другой вход на 127.0.0.1, используй приватное окно. Прежние пользователи и заявки с ноутбука в контейнер не копируются.

## Показ преподавателю

1. Останови обычный локальный runserver, если он работает. Введи `docker ps`. Покажи работающий контейнер и порты.
2. Выполни `docker compose exec web ls /app`. Покажи код приложения, шаблоны и стили внутри контейнера.
3. Открой сайт на порту 8080. Создай заявку через форму или в Postman через POST http://127.0.0.1:8080/api/applications/ с Body → raw → JSON.

```json
{"name":"Егор","email":"egor@example.com","service":1,"comment":"Проверка Docker"}
```

4. Покажи запись в разделе заявок. Выполни `docker compose restart web`, дождись запуска и обнови страницу. Данные сохраняются в именованном томе.
5. Дополнительно можно запустить `docker compose exec web python manage.py test board`. Тесты Django используют отдельную тестовую БД.

## Устройство

- Dockerfile описывает сборку образа Python с зависимостями, кодом Django, миграциями, шаблонами и статикой.
- .dockerignore ограничивает состав файлов для сборки. База с ноутбука, .git и виртуальное окружение исключены.
- compose.yaml задаёт сервис web, публикацию порта и отдельный том trpo_data.
- docker_settings.py подключает настройки L4 с отдельной SQLite и ключом в /app/data.
- docker_start.py применяет миграции. Если нет компании, загружает demo с услугами и сотрудниками. Затем запускает учебный сервер Django. Не используй этот вариант как публичный сервер.

## Повторный запуск и Git

- Остановить — `docker compose stop`. Возобновить — `docker compose start`.
- Изменил код — `docker compose up --build -d`. В образ кладётся копия кода.
- Удалить контейнер, сохранив именованный том — `docker compose down`. Для следующего запуска используй `docker compose up -d`. Не добавляй -v, если нужны данные.
- Если 8080 занят, замени в compose.yaml только 8080 на 8081, снова выполни `docker compose up -d` и используй 8081 в браузере и Postman.
- Если преподаватель просит передать образ отдельным файлом, выполни `docker save -o Last_task_TRPO.tar last-task-trpo:local`. Том с данными в образ не входит. Не отправляй tar в Git.

Для уже подключённого репозитория с настроенным push можно добавить только файлы дополнения.

```powershell
git add Dockerfile .dockerignore compose.yaml docker_settings.py docker_start.py DOCKER.md
git status
git commit -m "Add Docker setup for Django application"
git push
```
