from django.test import TestCase
from django.contrib.auth.models import User
from django.db import IntegrityError
from .models import Post, Comment, Category, Tag


class PostModelTest(TestCase):
    """Тесты для модели Post"""

    def setUp(self):
        self.post = Post.objects.create(
            title="Тестовый пост",
            content="Тестовое содержание поста",
            author="Test Author",
            rating=4
        )

    def test_post_creation(self):
        """Проверка создания поста"""
        self.assertEqual(self.post.title, "Тестовый пост")
        self.assertEqual(self.post.author, "Test Author")
        self.assertEqual(self.post.rating, 4)

    def test_post_str_method(self):
        """Проверка метода __str__"""
        self.assertEqual(str(self.post), "Тестовый пост")

    def test_post_business_methods(self):
        """Проверка бизнес-методов"""
        self.assertEqual(self.post.get_rating_percentage(), 0)
        self.assertFalse(self.post.is_popular())
        self.assertEqual(self.post.get_engagement_score(), 0)


class CommentModelTest(TestCase):
    """Тесты для модели Comment"""

    def setUp(self):
        self.post = Post.objects.create(
            title="Пост для комментариев",
            content="Содержание",
            author="Author"
        )
        self.comment = Comment.objects.create(
            post=self.post,
            author="Commenter",
            text="Комментарий",
            rating=5
        )

    def test_comment_creation(self):
        """Проверка создания комментария"""
        self.assertEqual(self.comment.author, "Commenter")
        self.assertEqual(self.comment.text, "Комментарий")
        self.assertEqual(self.comment.rating, 5)
        self.assertEqual(self.comment.post, self.post)

    def test_comment_str_method(self):
        """Проверка метода __str__"""
        self.assertEqual(str(self.comment), "Комментарий от Commenter")

    def test_comment_post_relationship(self):
        """Проверка связи комментария с постом"""
        self.assertEqual(self.post.comments.count(), 1)
        self.assertEqual(self.post.comments.first(), self.comment)


class CategoryModelTest(TestCase):
    """Тесты для модели Category"""

    def setUp(self):
        self.category = Category.objects.create(name="Технологии")

    def test_category_creation(self):
        self.assertEqual(self.category.name, "Технологии")

    def test_category_str(self):
        self.assertEqual(str(self.category), "Технологии")


class TagModelTest(TestCase):
    """Тесты для модели Tag"""

    def setUp(self):
        self.tag = Tag.objects.create(name="python")

    def test_tag_creation(self):
        self.assertEqual(self.tag.name, "python")