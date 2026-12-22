Вариант 10 — сайт компании «Рога и копыта»
Windows 11 / VS Code / PowerShell. Python 3.10 или новее.

Новая установка: откройте папку L4 с manage.py, выполните:
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py loaddata demo
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
Адрес: http://127.0.0.1:8000/

Выполните migrate, createsuperuser (если администратора ещё нет), runserver.
Не загружайте demo повторно, если хотите сохранить отредактированные данные.

Проверка: оставьте тестовую заявку, откройте «Заявки (админ)», войдите с созданным
логином и паролем, измените статус, проверьте фильтр и удаление.
/admin/ — стандартная админка для компании, услуг, сотрудников и заявок.
Тесты: .\.venv\Scripts\python.exe manage.py test board

ER.png — диаграмма прикладных моделей, без служебных таблиц Django.
Проект предназначен для локальной учебной демонстрации, DEBUG=True.
