from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    dependencies = [('board', '0001_initial')]
    operations = [
        migrations.RemoveField(model_name='employee', name='photo'),
        migrations.CreateModel(name='Application', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('name', models.CharField('Имя', max_length=150)),
            ('email', models.EmailField('Электронная почта', max_length=254)),
            ('comment', models.TextField('Комментарий', max_length=2000, blank=True)),
            ('status', models.CharField('Статус', max_length=10, choices=[('new','Новая'),('work','В работе'),('done','Выполнена')], default='new')),
            ('created_at', models.DateTimeField('Дата создания', auto_now_add=True)),
            ('service', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='applications', to='board.service', verbose_name='Услуга')),
        ]),
    ]
