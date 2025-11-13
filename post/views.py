from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView
from .models import Post, Author
from .forms import PostForm, AuthorForm


class HomeView(ListView):
    model = Post
    template_name = 'post/home.html'
    context_object_name = 'posts'


class PostDetailView(DetailView):
    model = Post
    template_name = 'post/post_detail.html'
    context_object_name = 'post'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'


class AddAuthorView(CreateView):
    model = Author
    form_class = AuthorForm
    template_name = 'post/add_author.html'

    
    def get_success_url(self):
        return reverse_lazy('add_post')


class AddPostView(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'post/add_post.html'
    success_url = reverse_lazy('home')

    def dispatch(self, request, *args, **kwargs):
        
        if not Author.objects.exists():
            return redirect('add_author')
        return super().dispatch(request, *args, **kwargs)
