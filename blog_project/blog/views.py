from rest_framework import generics, permissions
from rest_framework.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404
from .models import Post, Comment
from .serializers import PostSerializer, CommentSerializer

class PostListView(generics.ListCreateAPIView):
    serializer_class = PostSerializer
    
    def get_queryset(self):
        if self.request.method == 'GET':
            return Post.objects.filter(is_published=True)
        return Post.objects.all()
    
    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PostSerializer
    
    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            return Post.objects.filter(is_published=True) | Post.objects.filter(author=user)
        return Post.objects.filter(is_published=True)
    
    def check_object_permissions(self, request, obj):
        if request.method not in permissions.SAFE_METHODS and obj.author != request.user:
            raise PermissionDenied()


class CommentListView(generics.ListCreateAPIView):
    serializer_class = CommentSerializer
    
    def get_queryset(self):
        post = get_object_or_404(Post, id=self.kwargs['post_id'])
        return Comment.objects.filter(post=post, is_approved=True)
    
    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]
    
    def perform_create(self, serializer):
        post = get_object_or_404(Post, id=self.kwargs['post_id'])
        serializer.save(author=self.request.user, post=post)


class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CommentSerializer
    queryset = Comment.objects.all()
    
    def check_object_permissions(self, request, obj):
        if request.method not in permissions.SAFE_METHODS and obj.author != request.user:
            raise PermissionDenied()