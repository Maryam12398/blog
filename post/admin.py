from django.contrib import admin
from .models import Author,Post
# Register your models here.

# admin.site.register(Author)
# admin.site.register(Post)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title','author','publish_date')
    search_fields = ('title',)
    ordering = ('-publish_date',)

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name','email','phone')
    search_fields = ('name',)
