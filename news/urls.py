from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('', views.NewsArticleListView.as_view(), name='article_list'),
]
