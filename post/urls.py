from django.urls import path
from django.contrib.auth import views as auth_view
from .views import *

urlpatterns = [
    path('home', HomeView.as_view(), name='home'),
    path('post/<slug:slug>/', PostDetailView.as_view(), name='post_detail'),
    path('add-author/', AddAuthorView.as_view(), name='add_author'),
    path('add-post/', AddPostView.as_view(), name='add_post'),
    path('post/<slug:slug>/like/', LikePostView.as_view(), name='like_post'),
    path('post/<slug:slug>/comment/', CommentPostView.as_view(), name='comment_post'),
    path('', auth_view.LoginView.as_view(template_name='post/login.html'), name='login'),

    path('signup/', SignupView.as_view(), name='signup'),
    path('tag/<slug:tag_slug>/', PostsByTagView.as_view(), name='posts_by_tag'),
]


