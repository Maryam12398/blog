from django.urls import path
from .views import HomeView, PostDetailView, AddAuthorView, AddPostView,like_post
from . import views
from django.contrib.auth import views as auth_views
urlpatterns = [
    path('home', HomeView.as_view(), name='home'),
    path('post/<slug:slug>/', PostDetailView.as_view(), name='post_detail'),
    path('add-author/', AddAuthorView.as_view(), name='add_author'),
    path('add-post/', AddPostView.as_view(), name='add_post'),
    path('post/<slug:slug>/like/', like_post, name='like_post'),
    path('', auth_views.LoginView.as_view(template_name='post/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('signup/', views.signup_view, name='signup'),
    path('post/<slug:slug>/comment/', views.comment_post, name='comment_post'),

]

