from django.db import models
from django.contrib.auth.models import User
from tools.models import AITool


class NewsArticle(models.Model):
    tool = models.ForeignKey(AITool, on_delete=models.CASCADE, related_name='news_articles')
    title = models.CharField(max_length=300)
    content = models.TextField()
    published_date = models.DateField()
    source_link = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)

    class Meta:
        ordering = ['-published_date']
        indexes = [models.Index(fields=['tool', '-published_date'])]

    def __str__(self):
        return self.title


class Comment(models.Model):
    tool = models.ForeignKey(AITool, on_delete=models.CASCADE, related_name='comments')
    author = models.CharField(max_length=100)
    email = models.EmailField()
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        indexes = [models.Index(fields=['tool', '-created_at'])]

    def __str__(self):
        return f'Comment by {self.author} on {self.tool.name}'
