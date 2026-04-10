from django.urls import include, path
from . import views
from .views import (
    LikeToggleAPIView,
    LogoutView,
    PostLikeCountAPIView,
    CommentCreateAPIView,
    CommentListAPIView,
    CommentDeleteAPIView,
    CommentUpdateAPIView,
    PostBulkCreateAPIView,
    UserBulkCreateAPIView
)
from rest_framework import routers
router = routers.DefaultRouter()
router.register(r'posts', views.PostViewSet)
router.register(r'users', views.UserViewSet)

urlpatterns = [
    path('posts/bulk/', PostBulkCreateAPIView.as_view(),name='bulk-post'),
    path('users/bulk/', UserBulkCreateAPIView.as_view(),name='bulk-user'),
    path('', include(router.urls)),
    path('login/', views.LoginView.as_view(), name='login'),
    # path('posts/', views.PostListView.as_view(), name='post-list'),
    # path('posts/<int:pk>/', views.PostDetailView.as_view(), name='post-detail'),
    path('like/<uuid:post_id>/', LikeToggleAPIView.as_view(), name='like-toggle'),
    path('like-count/<uuid:post_id>/', PostLikeCountAPIView.as_view(), name='like-count'),

    # COMMENT
    path('comments/', CommentCreateAPIView.as_view(), name='comment-create'),
    path('comments/<uuid:post_id>/', CommentListAPIView.as_view(), name='comment-list'),
    path('comments/delete/<uuid:comment_id>/', CommentDeleteAPIView.as_view(), name='comment-delete'),
    path('comments/update/<uuid:comment_id>/', CommentUpdateAPIView.as_view(), name='comment-update'),
    
    path("api/logout/", LogoutView.as_view(), name="logout"),
   
]