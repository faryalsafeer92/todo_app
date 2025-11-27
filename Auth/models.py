from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    Phone_number = models.CharField(blank=True)
    # first_name = models.CharField(max_length=20)
    # last_name = models.CharField(max_length=20)
    # username = models.CharField(unique=True)
    # email = models.CharField(unique=True)
    # is_valid =models.BooleanField(default=False)
    # password = models.CharField(max_length=11)

    def __str__(self):
        return self.username