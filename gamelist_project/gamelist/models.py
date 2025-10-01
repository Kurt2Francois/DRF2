from django.db import models

# Create your models here.

class Game(models.Model):
    title = models.CharField(max_length=240)
    developers = models.CharField(max_length=240)
    genre = models.CharField(max_length=100)
    description = models.TextField()
    publish_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)


def __str__(self):
    return self.title