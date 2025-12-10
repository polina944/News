from django.urls import path
from news.views import PostListView, PostDetailView

# http://127.0.0.1:8000/news/

urlpatterns = [
    path('', PostListView.as_view(), name='post_list'),
    path('<int:pk>/', PostDetailView.as_view(), name='post_detail'),
]
