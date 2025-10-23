from django.db import models
from django.contrib.auth.models import User

class MovieEntry(models.Model):
   user = models.ForeignKey(User,on_delete=models.CASCADE, related_name="top_movies" )
   tmdb_id = models.IntegerField()
   title = models.CharField(max_length=255)
   description = models.TextField(blank=True, null=True)
   poster_path = models.CharField(max_length=300, blank=True,null=True)
   release_date = models.DateField(blank=True, null=True)
   position = models.PositiveSmallIntegerField(null=True, blank=True)
   note = models.TextField(blank=True, null=True)
   create_at = models.DateTimeField(auto_now_add=True)
   update_at = models.DateTimeField(auto_now_add=True)
   
   class Meta:
       unique_together= ('user','position')
       ordering = ['position']
       
   def __str__(self):
        return f"{self.position}. {self.title} ({self.user.username})"
    
class SongEntry(models.Model):
    user =models.ForeignKey(User, on_delete=models.CASCADE, related_name="top_Songs")    
    tmdb_id = models.IntegerField()
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    poster_path = models.CharField(max_length=300, blank=True,null=True)
    release_date = models.DateField(blank=True, null=True)
    position = models.PositiveSmallIntegerField(null=True, blank=True)
    note = models.TextField(blank=True, null=True)
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now_add=True)
   
    class Meta:
       unique_together= ('user','position')
       ordering = ['position']
       
    def __str__(self):
        return f"{self.position}. {self.title} ({self.user.username})"