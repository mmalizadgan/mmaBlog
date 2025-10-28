from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


# Create your models here.
class Post (models.Model):
    titel = models.CharField(max_length=250)
    content = models.TextField()
    date_posted =models.DateTimeField(default=timezone.now)
    author =models.ForeignKey(User , on_delete=models.CASCADE)
    post_image =models.ImageField(null= True, blank= True, upload_to='images/')
    
    def __str__(self):
        return self.titel

