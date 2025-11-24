from django.contrib import admin
from .models import Todo

class TodoAdmin(admin.ModelAdmin):
    list_display = ('title', 'due_date', 'resolved')  # changed from 'is_resolved'
    list_filter = ('resolved', 'due_date')            # changed from 'is_resolved'
    search_fields = ('title', 'description')
    ordering = ('due_date',)

admin.site.register(Todo, TodoAdmin)