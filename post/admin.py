from django.contrib import admin
from .models import Post, Author, BlogUser, Tag, Like, comment 

admin.site.register(Tag) 
admin.site.register(BlogUser)
admin.site.register(Like)
admin.site.register(comment)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'author',
        'publish_date',
        'display_tags', 
    )
    search_fields = ('title', 'content') 
    ordering = ('-publish_date',)

    def display_tags(self, obj):
        return ", ".join([tag.name for tag in obj.tags.all()])
    display_tags.short_description = 'Tags'


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name','email','phone')
    search_fields = ('name',)