# post/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Like,comment

@receiver(post_save, sender=Like)
def notify_author_when_liked(sender, instance, created, **kwargs):
    if created:
        blog = instance.blog
        author = blog.author
        liked_by = instance.like_by
        print(f"Notification: {author.name}, your blog '{blog.title}' was liked by {liked_by.name}!")


@receiver(post_save, sender=comment)
def notify_author_when_comment(sender, instance, created, **kwargs):
    if created:
        blog = instance.blog
        author = blog.author
        comment_by = instance.comment_by
        print(f"Notification: {author.name}, your blog '{blog.title}' was liked by {comment_by.name}!")