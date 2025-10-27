from django.db import models
from django.utils.timezone import now as date_now

# Create your models here.

class Task(models.Model):
    title = models.CharField(max_length=200)
    date_created = models.DateTimeField(default=date_now)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title