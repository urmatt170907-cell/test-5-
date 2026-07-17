from django.urls import path
from .views import (
    PostListCreateView,
    PostDetailView,
    CommentCreateView,
    CommentListView
)


urlpatterns = [
    path('posts/', PostListCreateView.as_view()),
    path('posts/<int:pk>/', PostDetailView.as_view()),

    path(
        'posts/<int:pk>/comments/',
        CommentCreateView.as_view()
    ),

    path(
        'posts/<int:pk>/comments/list/',
        CommentListView.as_view()
    ),
]