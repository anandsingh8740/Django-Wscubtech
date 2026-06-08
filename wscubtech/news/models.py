from django.db import models
from tinymce.models import HTMLField
from autoslug import AutoSlugField

class News(models.Model):   # models.Model   inherit the Model class from models
    news_title = models.CharField(max_length=100)
    news_des = HTMLField()  # for rich text editor

# slug = AutoSlugField(populate_from='news_title', unique=True, null=True, default = None)
    news_image = models.FileField(upload_to='news/', max_length= 250, null = True, default= None) # upload_to -> it will create the folder name inside the media folder.z
    new_slug = AutoSlugField(populate_from='news_title', unique=True, null=True, default=None) # generate slug from news_title field.


# Create your models here.
