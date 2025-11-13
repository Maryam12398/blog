from django.urls import path
from .views import HomeView, PostDetailView, AddAuthorView, AddPostView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('post/<slug:slug>/', PostDetailView.as_view(), name='post_detail'),
    path('add-author/', AddAuthorView.as_view(), name='add_author'),
    path('add-post/', AddPostView.as_view(), name='add_post'),
]

