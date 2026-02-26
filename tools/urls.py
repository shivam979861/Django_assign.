from django.urls import path
from . import views

app_name = 'tools'

urlpatterns = [
    path('', views.AIToolListView.as_view(), name='tool_list'),
    path('add-tool/', views.AIToolCreateView.as_view(), name='tool_add'),
    path('search/', views.tool_search, name='tool_search'),
    path('<int:pk>/', views.AIToolDetailView.as_view(), name='tool_detail'),
    path('<int:pk>/edit/', views.AIToolUpdateView.as_view(), name='tool_edit'),
    path('<int:pk>/delete/', views.AIToolDeleteView.as_view(), name='tool_delete'),
    path('<int:pk>/comment/', views.add_comment, name='add_comment'),
]
