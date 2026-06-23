from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField("Название", max_length=100, unique=True)
    def __str__(self):
        return self.name
    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class Tag(models.Model):
    name = models.CharField("Название", max_length=50, unique=True)
    def __str__(self):
        return self.name
    class Meta:
        verbose_name = "Тег"
        verbose_name_plural = "Теги"


class Post(models.Model):
    title = models.CharField("Заголовок", max_length=200)
    content = models.TextField("Текст")
    author = models.CharField("Автор", max_length=100, default="Admin")
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="posts", verbose_name="Категория"
    )
    tags = models.ManyToManyField(Tag, blank=True, verbose_name="Теги", related_name="posts")
    rating = models.IntegerField("Рейтинг", default=0)
    views_count = models.IntegerField("Просмотры", default=0)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    def __str__(self):
        return self.title

    def get_rating_percentage(self):
        total = self.comments.count()
        if total == 0:
            return 0
        positive = self.comments.filter(rating__gte=4).count()
        return round((positive / total) * 100)

    def is_popular(self):
        return self.comments.count() > 10 and self.rating > 4

    def get_engagement_score(self):
        return self.comments.count() * 2 + self.views_count

    class Meta:
        verbose_name = "Пост"
        verbose_name_plural = "Посты"
        ordering = ["-created_at"]


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments", verbose_name="Пост")
    author = models.CharField("Имя", max_length=50)
    text = models.TextField("Комментарий")
    rating = models.IntegerField("Оценка", default=0, choices=[(i, str(i)) for i in range(1, 6)])
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    def __str__(self):
        return f"Комментарий от {self.author}"

    class Meta:
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"
        ordering = ["-created_at"]


class Habit(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="habits")
    name = models.CharField("Название", max_length=100)
    icon = models.CharField("Иконка", max_length=50, default="🔥")
    completed_today = models.BooleanField("Выполнена сегодня", default=False)
    streak = models.IntegerField("Дней подряд", default=0)
    total_completed = models.IntegerField("Всего выполнений", default=0)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    def __str__(self):
        return f"{self.icon} {self.name}"

    class Meta:
        verbose_name = "Привычка"
        verbose_name_plural = "Привычки"
        ordering = ["-created_at"]


class Project(models.Model):
    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание")
    image = models.ImageField("Изображение", upload_to='projects/', null=True, blank=True)
    github_link = models.URLField("Ссылка на GitHub", blank=True)
    demo_link = models.URLField("Ссылка на демо", blank=True)
    tech_stack = models.CharField("Технологии", max_length=200, blank=True)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)
    updated_at = models.DateTimeField("Дата обновления", auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Проект"
        verbose_name_plural = "Проекты"
        ordering = ["-created_at"]