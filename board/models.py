from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField()

    def __str__(self):
        return self.name

class Service(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='services')
    name = models.CharField(max_length=150)
    description = models.TextField()

    def __str__(self):
        return self.name

class Employee(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='employees')
    name = models.CharField(max_length=150)
    position = models.CharField(max_length=150)

    def __str__(self):
        return self.name


class Application(models.Model):
    class Status(models.TextChoices):
        NEW = 'new', 'Новая'
        WORK = 'work', 'В работе'
        DONE = 'done', 'Выполнена'

    service = models.ForeignKey(Service, on_delete=models.PROTECT, related_name='applications', verbose_name='Услуга')
    name = models.CharField('Имя', max_length=150)
    email = models.EmailField('Электронная почта')
    comment = models.TextField('Комментарий', max_length=2000, blank=True)
    status = models.CharField('Статус', max_length=10, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)

    def __str__(self):
        return f'Заявка №{self.pk}'
