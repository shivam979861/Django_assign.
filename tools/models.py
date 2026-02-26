from django.db import models
from django.core.exceptions import ValidationError
from django.utils.timezone import now


class AITool(models.Model):
    name = models.CharField(max_length=200, unique=True)
    company = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    description = models.TextField()
    website = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    view_count = models.IntegerField(default=0)

    class Meta:
        ordering = ['-created_at']
        indexes = [models.Index(fields=['name']), models.Index(fields=['category'])]

    def __str__(self):
        return self.name

    def clean(self):
        if AITool.objects.filter(name__iexact=self.name).exclude(pk=self.pk).exists():
            raise ValidationError(f'A tool named "{self.name}" already exists (case-insensitive).')
