from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator,MaxValueValidator
# Create your models here.
class StreamPlatform(models.Model):
    
    name=models.CharField(max_length=30)
    about=models.CharField(max_length=150)
    website=models.URLField(max_length=100)
    def __str__(self):
        return self.name

class WatchList(models.Model):
    avg_rating=models.FloatField(default=0)
    number_rating=models.IntegerField(default=0)
    title=models.CharField(max_length=50)
    storyLine=models.CharField(max_length=200)
    platform=models.ForeignKey(StreamPlatform,on_delete=models.CASCADE,related_name='watchlist',default=None)
    active=models.BooleanField(default=True)
    created=models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.title
class Review(models.Model):
    review_user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    rating=models.PositiveIntegerField(validators=[MinValueValidator(1),MaxValueValidator(5)])
    description=models.CharField(max_length=200,null=True)
    created=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    active=models.BooleanField(default=True)
    watchlist=models.ForeignKey(WatchList,on_delete=models.CASCADE,related_name='reviews')
    def __str__(self):
        return f"{str(self.id)}"
    