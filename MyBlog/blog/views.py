from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST
from .forms import BlogPostForm, LoginForm, SignupForm
from .models import BlogPost
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Q
from django.core.paginator import Paginator

@never_cache
def signup_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully.")
            return redirect("signup")
    else:
        form = SignupForm()

    return render(request, "signup.html", {"form": form})

@never_cache
def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            next_url = request.GET.get("next")
            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)
            return redirect(settings.LOGIN_REDIRECT_URL)
    
    else:
        form = LoginForm()

    return render(request, "login.html", {"form": form})

@require_POST
def logout_view(request):
    logout(request)
    return redirect("login")

@never_cache
def home_view(request):
    query = request.GET.get("q", "").strip()
    posts = BlogPost.objects.select_related("author")

    if query:
        posts = posts.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )

    paginator = Paginator(posts, 8)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(request, "home.html", {"page_obj": page_obj, "query": query})

@never_cache
@login_required
def profile_view(request):
    return render(request, "profile.html")

@login_required
def post_create_view(request):
    if request.method == "POST":
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, "Post created successfully.")
            return redirect("home")
    else:
        form = BlogPostForm()

    return render(request, "blog_form.html", {"form": form})

def post_detail_view(request, post_id):
    post = get_object_or_404(
        BlogPost.objects.select_related("author"),
        id=post_id,
    )
    return render(request, "blog_detail.html", {"post": post})

@login_required
def post_update_view(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id, author=request.user)

    if request.method == "POST":
        form = BlogPostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Post updated successfully.")
            return redirect("post_detail", post_id=post.id)
    else:
        form = BlogPostForm(instance=post)

    return render(request, "blog_form.html", {"form": form, "post": post})

@login_required
@require_POST
def post_delete_view(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id, author=request.user)
    post.delete()
    messages.success(request, "Post deleted successfully.")
    return redirect("home")