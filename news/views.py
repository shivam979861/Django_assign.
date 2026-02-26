from django.views.generic import ListView
from .models import NewsArticle


class NewsArticleListView(ListView):
    model = NewsArticle
    template_name = 'news/article_list.html'
    context_object_name = 'articles'
    ordering = ['-published_date']
