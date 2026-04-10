import uuid
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    image=models.ImageField(upload_to="profile_images/",null=True,blank=True)
    @property
    def image_url(self):
        if self.image and hasattr(self.image, "url"):
            return self.image.url
        else:
            return None
    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"
            
    

class Post(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="posts")
    title=models.CharField(max_length=100)
    content=models.TextField()
    create_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    image=models.ImageField(upload_to="images/",null=True,blank=True)
    @property
    def image_url(self):
        if self.image and hasattr(self.image, "url"):
            return self.image.url
        else:
            return None
    def __str__(self):
        return self.title
    
class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="liked_posts")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="likes")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'post')

class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    
    content = models.TextField()
    
    # 🔥 THIS IS THE IMPORTANT PART
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='replies'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.content[:20]}"
            
        
    
        