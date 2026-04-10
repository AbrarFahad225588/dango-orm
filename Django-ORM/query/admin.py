from calendar import c

from django.contrib import admin
from .models import Post,User,Like,Comment

class PostAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "create_at", "update_at")
    search_fields = ("title",)
    list_filter = ("create_at", "update_at")
    
admin.site.register(Post, PostAdmin)    

class UserAdmin(admin.ModelAdmin):
    list_display = ("id", "username", "email")
    search_fields = ("username", "email")
admin.site.register(User, UserAdmin)

class LikeAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "post", "created_at")
    search_fields = ("user__username", "post__title")
class CommentAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "post", "content", "created_at")
    search_fields = ("user__username", "post__title", "content")
admin.site.register(Like, LikeAdmin)
admin.site.register(Comment, CommentAdmin)
    