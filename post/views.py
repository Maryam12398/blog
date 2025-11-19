from django.shortcuts import redirect,get_object_or_404,render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView
from .models import Post, Author,Like,BlogUser,comment
from .forms import PostForm, AuthorForm,SignupForm
from django.contrib.auth.decorators import login_required
from django.views.generic import FormView

from django.contrib.auth import login
from taggit.models import Tag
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

@login_required
def like_post(request, slug):
    post = get_object_or_404(Post, slug=slug)

    blog_user, created = BlogUser.objects.get_or_create(
        name=request.user.username,   # match by username
        defaults={'email': request.user.email}  # set email if creating
    )

    
    already_liked = Like.objects.filter(blog=post, like_by=blog_user).exists()

    if not already_liked:
        Like.objects.create(blog=post, like_by=blog_user)

    return redirect('post_detail', slug=slug)

@login_required
def comment_post(request, slug):
    post = get_object_or_404(Post, slug=slug)

    blog_user = BlogUser.objects.get(name=request.user.username,)
    
    if request.method == "POST":
        text = request.POST.get("comment_text")
        comment.objects.create(
            blog = post,
            comment_by = blog_user,
            comment_text = text

        )

    return redirect('post_detail', slug=slug)

def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        name = request.POST.get('name')  # optional display name from form

        if form.is_valid():
            # Create User
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            # Create BlogUser without 'user' field
            BlogUser.objects.create(
                name=name if name else user.username,  # fallback to username
                email=user.email
            )

            login(request, user)
            return redirect('home')
    else:
        form = SignupForm()

    return render(request, 'post/signup.html', {'form': form})