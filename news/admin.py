from django.contrib import admin
from .models import NewsArticle, Comment

@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = ('title','tool','published_date','created_at')
    search_fields = ('title','content')
    list_filter = ('published_date','created_at')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'tool', 'approved', 'created_at')
    search_fields = ('author', 'email', 'text')
    list_filter = ('approved', 'created_at')
    actions = ['approve_comments']

    def approve_comments(self, request, queryset):
        queryset.update(approved=True)
    approve_comments.short_description = 'Approve selected comments'
