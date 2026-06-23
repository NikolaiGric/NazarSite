from django.urls import path
from main.views import (
    home,
    about,
    projects,
    create_project,
    edit_project,
    delete_project,
    habits,
    toggle_habit,
    delete_habit,
    register,
    profile,
    edit_profile,
    user_login,
    user_logout,
    PostListView,
    PostDetailView,
    PostCreateView,
    PostUpdateView,
    PostDeleteView,
    analytics,
    random_post,
)

urlpatterns = [
    path("", home, name="home"),
    path("about/", about, name="about"),
    
    # Проекты
    path("projects/", projects, name="projects"),
    path("projects/create/", create_project, name="create_project"),
    path("projects/edit/<int:id>/", edit_project, name="edit_project"),
    path("projects/delete/<int:id>/", delete_project, name="delete_project"),
    
    # Привычки
    path("habits/", habits, name="habits"),
    path("habits/toggle/<int:id>/", toggle_habit, name="toggle_habit"),
    path("habits/delete/<int:id>/", delete_habit, name="delete_habit"),
    
    # Блог
    path("blog/", PostListView.as_view(), name="blog"),
    path("post/<int:id>/", PostDetailView.as_view(), name="post_detail"),
    path("create/", PostCreateView.as_view(), name="create_post"),
    path("edit/<int:id>/", PostUpdateView.as_view(), name="edit_post"),
    path("delete/<int:id>/", PostDeleteView.as_view(), name="delete_post"),
    path("random/", random_post, name="random_post"),
    
    # Аналитика
    path("analytics/", analytics, name="analytics"),
    
    # Аутентификация
    path("register/", register, name="register"),
    path("login/", user_login, name="login"),
    path("logout/", user_logout, name="logout"),
    path("profile/", profile, name="profile"),
    path("profile/edit/", edit_profile, name="edit_profile"),
]