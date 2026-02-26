from django.contrib import admin
from .models import AITool

@admin.register(AITool)
class AIToolAdmin(admin.ModelAdmin):
    list_display = ('name', 'company', 'category', 'view_count', 'created_at', 'updated_at')
    search_fields = ('name','company','category')
    list_filter = ('category','created_at')
    readonly_fields = ('created_at', 'updated_at', 'view_count')
    ordering = ('-created_at',)
