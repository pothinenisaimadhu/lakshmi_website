from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User



class post(models.Model):
    title =models.CharField(max_length=100)
    content =models.TextField()
    conimg =models.ImageField()
    date_posted =models.DateTimeField(auto_now_add=True)
    author=models.ForeignKey(User,on_delete=models.CASCADE)
    
    
    def __str__(self):
        return self.title

    