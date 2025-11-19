from django.db import models
from django.utils.text import slugify
from django.utils import timezone
# from django.contrib.auth.models import User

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
    


class BlogUser(models.Model):
  
  name = models.CharField(max_length=100)
  email = models.EmailField(blank=False, null=False)
  
  def __str__(self):
     return self.name

class Like(models.Model):
   blog = models.ForeignKey(Post, on_delete= models.CASCADE)
   like_by = models.ForeignKey(BlogUser, on_delete=models.CASCADE)
   like_at = models.DateTimeField(auto_now_add=True)
   class Meta:
        unique_together = ('blog', 'like_by')
   def __str__(self):
      return f"{self.like_by.name} liked {self.blog.title}"

class comment(models.Model):
   blog = models.ForeignKey(Post,on_delete=models.CASCADE)
   comment_by = models.ForeignKey(BlogUser,on_delete=models.CASCADE)
   comment_text = models.TextField(default="comment")
   comment_at = models.DateTimeField(auto_now_add=True)
   def __str__(self):
      return f"{self.comment_by.name} comment {self.blog.title}"