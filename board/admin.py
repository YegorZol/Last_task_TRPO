from django.contrib import admin
from .models import Company, Service, Employee, Application

admin.site.register(Company)
admin.site.register(Service)
admin.site.register(Employee)

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'service', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('name', 'email')
    readonly_fields = ('created_at',)
