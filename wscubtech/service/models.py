from django.db import models


class Service(models.Model):   # models.Model   inherit the Model class from models module.
    service_icon = models.CharField(max_length=50)
    service_title = models.CharField(max_length=50)
    service_des = models.TextField()

# Create your models here.