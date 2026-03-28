from django.urls import path
from . import views

urlpatterns = [
    path('posts/', views.PostListView.as_view()),
    path('posts/<int:pk>/', views.PostDetailView.as_view()),
    path('posts/<int:post_id>/comments/', views.CommentListView.as_view()),
    path('posts/<int:post_id>/comments/<int:pk>/', views.CommentDetailView.as_view()),
]