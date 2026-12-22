"""Первый и последующие запуски учебного сайта."""
import os
import sys
import django
from django.core.management import call_command

django.setup()
from board.models import Company

call_command("migrate", interactive=False)
if not Company.objects.exists():
    call_command("loaddata", "demo")

os.execv(sys.executable, [
    sys.executable, "manage.py", "runserver", "0.0.0.0:8000", "--noreload"
])
