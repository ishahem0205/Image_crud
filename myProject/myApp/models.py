from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=100, null=True)
    age=models.BooleanField(null=True)
    dept=models.CharField(max_length=20, null=True)
    date=models.DateField(null=True)
    img=models.ImageField(null=True, upload_to='Media/profile')   
    def __str__(self):
        return self.name
