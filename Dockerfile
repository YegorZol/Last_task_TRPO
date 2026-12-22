FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DJANGO_SETTINGS_MODULE=docker_settings
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && useradd --create-home student \
    && mkdir -p /app/data \
    && chown student:student /app/data
COPY manage.py docker_settings.py docker_start.py ./
COPY L4/ ./L4/
COPY board/ ./board/
COPY templates/ ./templates/
COPY static/ ./static/
USER student
EXPOSE 8000
CMD ["python", "docker_start.py"]
