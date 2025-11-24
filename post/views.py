from django.shortcuts import redirect, get_object_or_404, render
from django.urls import reverse_lazy
from django.views.generic import (
    ListView, DetailView, CreateView, View, FormView
)
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import login

from .models import Post, Author, Like, comment, Tag
from .forms import PostForm, AuthorForm, SignupForm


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

class LikePostView(LoginRequiredMixin, View):
    def post(self, request, slug):
        post = get_object_or_404(Post, slug=slug)
        blog_user = request.user

        already_liked = Like.objects.filter(
            blog=post,
            like_by=blog_user
        ).exists()

        if not already_liked:
            Like.objects.create(blog=post, like_by=blog_user)

        return redirect('post_detail', slug=slug)

    def get(self, request, slug):
        return self.post(request, slug)


class CommentPostView(LoginRequiredMixin, View):
    def post(self, request, slug):
        post = get_object_or_404(Post, slug=slug)

        comment_text = request.POST.get("comment_text")
        comment_tags = request.POST.get("comment_tags")

        if comment_text:
            new_comment = comment.objects.create(
                blog=post,
                comment_by=request.user,
                comment_text=comment_text
            )

            if comment_tags:
                tags_list = [t.strip() for t in comment_tags.split(",") if t.strip()]
                new_comment.tags.add(*tags_list)

        return redirect('post_detail', slug=slug)


class SignupView(FormView):
    template_name = 'post/signup.html'
    form_class = SignupForm
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        user = form.save(commit=False)
        user.set_password(form.cleaned_data["password"])
        user.save()

        login(self.request, user)
        return super().form_valid(form)

class PostsByTagView(ListView):
    model = Post
    template_name = 'post/home.html'
    context_object_name = 'posts'

    def get_queryset(self):
        tag_slug = self.kwargs.get('tag_slug')
        tag = get_object_or_404(Tag, slug=tag_slug)
        return Post.objects.filter(tags=tag).order_by('-publish_date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tag_slug = self.kwargs.get('tag_slug')
        tag = get_object_or_404(Tag, slug=tag_slug)

        context['current_tag'] = tag.name
        context['tag_slug'] = tag_slug
        return context
