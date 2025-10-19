from django.db import models

# Create your models here.
class Story(models.Model):
    title = models.CharField(max_length=200)
    author_persona = models.CharField(max_length=100)
    hero = models.CharField(max_length=100)
    setting = models.CharField(max_length=100)
    moral = models.CharField(max_length=100)
    tone = models.CharField(max_length=100)
    length = models.IntegerField(default=5)
    language = models.CharField(max_length=10, default='ko')
    content = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


def __str__(self):
    return self.title