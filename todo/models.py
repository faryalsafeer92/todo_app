from django.db import models

# Create your models here.
from django.db import models

choices=[("COMPLETED","completed"),("PENDING","pending"),("IN_PROGRESS","in progress")]
# Create your models here.
class todo(models.Model):
    title=models.CharField(max_length=30)
    description=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    status=models.CharField(choices=choices,default="pending")