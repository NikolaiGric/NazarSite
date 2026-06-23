from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User, Group
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Avg, Q
import random

from .models import Post, Comment, Category, Tag, Habit, Project


class AuthorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.groups.filter(name="Author").exists()


# ========== СТРАНИЦЫ ==========
def home(request):
    popular_posts = Post.objects.order_by('-views_count')[:5]
    return render(request, 'main/home.html', {'popular_posts': popular_posts})

def about(request):
    return render(request, 'main/about.html')


# ========== ПРОЕКТЫ ==========
def projects(request):
    projects_list = Project.objects.all().order_by('-created_at')
    return render(request, 'main/projects.html', {'projects': projects_list})


@login_required
def create_project(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        image = request.FILES.get("image")
        github_link = request.POST.get("github_link")
        demo_link = request.POST.get("demo_link")
        tech_stack = request.POST.get("tech_stack")

        Project.objects.create(
            title=title,
            description=description,
            image=image,
            github_link=github_link,
            demo_link=demo_link,
            tech_stack=tech_stack
        )
        return redirect("projects")

    return render(request, "main/projects/create.html")


@login_required
def edit_project(request, id):
    project = get_object_or_404(Project, id=id)
    if request.method == "POST":
        project.title = request.POST.get("title")
        project.description = request.POST.get("description")
        if request.FILES.get("image"):
            project.image = request.FILES.get("image")
        project.github_link = request.POST.get("github_link")
        project.demo_link = request.POST.get("demo_link")
        project.tech_stack = request.POST.get("tech_stack")
        project.save()
        return redirect("projects")

    return render(request, "main/projects/edit.html", {"project": project})


@login_required
def delete_project(request, id):
    project = get_object_or_404(Project, id=id)
    project.delete()
    return redirect("projects")


# ========== ПРИВЫЧКИ ==========
@login_required
def habits(request):
    if request.method == "POST":
        name = request.POST.get("name")
        icon = request.POST.get("icon", "🔥")
        if name:
            Habit.objects.create(user=request.user, name=name, icon=icon)
        return redirect("habits")
    
    habits_list = Habit.objects.filter(user=request.user)
    return render(request, 'main/habits.html', {'habits': habits_list})


@login_required
def toggle_habit(request, id):
    habit = get_object_or_404(Habit, id=id, user=request.user)
    habit.completed_today = not habit.completed_today
    if habit.completed_today:
        habit.streak += 1
        habit.total_completed += 1
    else:
        habit.streak = 0
    habit.save()
    return redirect("habits")


@login_required
def delete_habit(request, id):
    habit = get_object_or_404(Habit, id=id, user=request.user)
    habit.delete()
    return redirect("habits")


# ========== БЛОГ (CBV) ==========
class PostListView(ListView):
    model = Post
    template_name = "main/blog.html"
    context_object_name = "posts"
    ordering = ["-created_at"]


class PostDetailView(DetailView):
    model = Post
    template_name = "main/blog/detail.html"
    context_object_name = "post"
    pk_url_kwarg = "id"

    def get(self, request, *args, **kwargs):
        self.object = self.get_object()
        self.object.views_count += 1
        self.object.save()
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["comments"] = Comment.objects.filter(post=self.object).order_by('-created_at')
        context["similar_posts"] = Post.objects.filter(
            category=self.object.category
        ).exclude(id=self.object.id)[:3]
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        author = request.POST.get("author")
        text = request.POST.get("text")
        rating = request.POST.get("rating", 5)
        
        if author and text:
            Comment.objects.create(
                post=self.object,
                author=author,
                text=text,
                rating=int(rating)
            )
        return redirect('post_detail', id=self.object.id)


class PostCreateView(LoginRequiredMixin, AuthorRequiredMixin, CreateView):
    model = Post
    template_name = "main/blog/create.html"
    fields = ["title", "content"]
    success_url = reverse_lazy("blog")


class PostUpdateView(LoginRequiredMixin, AuthorRequiredMixin, UpdateView):
    model = Post
    template_name = "main/blog/edit.html"
    fields = ["title", "content"]
    pk_url_kwarg = "id"
    success_url = reverse_lazy("blog")


class PostDeleteView(LoginRequiredMixin, AuthorRequiredMixin, DeleteView):
    model = Post
    pk_url_kwarg = "id"
    success_url = reverse_lazy("blog")

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)


@login_required
def random_post(request):
    posts = Post.objects.all()
    if posts:
        post = random.choice(posts)
        return redirect('post_detail', id=post.id)
    return redirect('blog')


# ========== АУТЕНТИФИКАЦИЯ ==========
def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "main/auth/register.html", {
                'error': 'Пользователь с таким именем уже существует'
            })

        user = User.objects.create_user(username=username, password=password)
        reader_group = Group.objects.get(name="Reader")
        user.groups.add(reader_group)
        return redirect("login")

    return render(request, "main/auth/register.html")


def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("blog")

    return render(request, "main/auth/login.html")


def user_logout(request):
    logout(request)
    return redirect("blog")


@login_required
def profile(request):
    user_posts = Post.objects.filter(author=request.user.username)
    user_comments = Comment.objects.filter(author=request.user.username)
    context = {
        'total_posts': user_posts.count(),
        'total_comments': user_comments.count(),
        'avg_rating': user_posts.aggregate(avg=Avg('rating'))['avg'] or 0,
    }
    return render(request, 'main/auth/profile.html', context)


@login_required
def edit_profile(request):
    try:
        profile = request.user.profile
    except:
        from users.models import Profile
        profile = Profile.objects.create(user=request.user)
    
    if request.method == "POST":
        request.user.first_name = request.POST.get("first_name")
        request.user.last_name = request.POST.get("last_name")
        request.user.email = request.POST.get("email")
        profile.bio = request.POST.get("bio")
        if request.FILES.get("avatar"):
            profile.avatar = request.FILES.get("avatar")
        request.user.save()
        profile.save()
        return redirect("profile")
    return render(request, "main/auth/edit_profile.html", {"profile": profile})


# ========== АНАЛИТИКА ==========
def analytics(request):
    posts = Post.objects.annotate(
        comment_count=Count('comments')
    ).select_related('category').all()
    
    search = request.GET.get('search', '')
    if search:
        posts = posts.filter(
            Q(title__icontains=search) | Q(content__icontains=search)
        )
    
    category_id = request.GET.get('category', '')
    if category_id:
        posts = posts.filter(category_id=category_id)
    
    min_rating = request.GET.get('min_rating', '')
    if min_rating:
        posts = posts.filter(rating__gte=int(min_rating))
    
    min_comments = request.GET.get('min_comments', '')
    if min_comments:
        posts = posts.filter(comment_count__gte=int(min_comments))
    
    sort = request.GET.get('sort', '-rating')
    posts = posts.order_by(sort)
    
    total_posts = Post.objects.count()
    total_comments = Comment.objects.count()
    avg_rating = Post.objects.aggregate(avg=Avg('rating'))['avg'] or 0
    
    top_authors = Post.objects.values('author').annotate(
        post_count=Count('id'),
        avg_rating=Avg('rating')
    ).order_by('-post_count')[:5]
    
    categories = Category.objects.annotate(
        post_count=Count('posts'),
        avg_rating=Avg('posts__rating')
    ).order_by('-post_count')
    
    popular_tags = Tag.objects.annotate(
        post_count=Count('posts')
    ).order_by('-post_count')[:10]
    
    recent_comments = Comment.objects.select_related('post').order_by('-created_at')[:10]
    
    context = {
        'posts': posts,
        'categories': categories,
        'popular_tags': popular_tags,
        'top_authors': top_authors,
        'recent_comments': recent_comments,
        'total_posts': total_posts,
        'total_comments': total_comments,
        'avg_rating': round(avg_rating, 2),
        'search': search,
        'category_id': category_id,
        'min_rating': min_rating,
        'min_comments': min_comments,
        'sort': sort,
    }
    
    return render(request, 'main/analytics.html', context)