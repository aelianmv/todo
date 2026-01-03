from django.contrib import admin
from .models import task


class taskadmin(admin.ModelAdmin):
    list_display = ('task','created_at','is_completed')
# Register your models here.
admin.site.register(task,taskadmin) 