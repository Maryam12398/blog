from django.db import models
from django.utils.text import slugify
from django.utils import timezone

# Create your models here.
class Author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=False, null=False)
    phone = models.CharField(max_length=15,blank=False, null= False)
    address = models.CharField(max_length=50)
    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField(max_length=50)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    publish_date = models.DateTimeField(default=timezone.now)
    content = models.TextField(default='No content yet')
    slug = models.SlugField(blank=True)  

    def save(self, *args, **kwargs):
      if not self.slug:
        self.slug = slugify(self.title)
      super().save(*args, **kwargs)


    def __str__(self):
        return self.title
    
    