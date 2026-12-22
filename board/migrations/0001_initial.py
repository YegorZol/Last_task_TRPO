from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name='Company', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('name', models.CharField(max_length=150)), ('description', models.TextField())]),
        migrations.CreateModel(name='Service', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('name', models.CharField(max_length=150)), ('description', models.TextField()), ('company', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='services', to='board.company'))]),
        migrations.CreateModel(name='Employee', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('name', models.CharField(max_length=150)), ('position', models.CharField(max_length=150)), ('photo', models.URLField()), ('company', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='employees', to='board.company'))]),
    ]
