from django.contrib import admin
from .models import Post, Comment, Category, Tag, Habit, Project


admin.site.site_header = "⚡ Next Level — Администрирование"
admin.site.site_title = "Next Level Admin"
admin.site.index_title = "📊 Управление контентом"


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 1
    fields = ('author', 'text', 'rating', 'created_at')
    readonly_fields = ('created_at',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'category', 'rating', 'views_count', 'comments_count', 'created_at')
    list_display_links = ('id', 'title')
    list_filter = ('category', 'tags', 'created_at', 'author')
    search_fields = ('title', 'content', 'author')
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at',)
    inlines = (CommentInline,)

    def comments_count(self, obj):
        return obj.comments.count()
    comments_count.short_description = "💬 Комментариев"


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'post', 'author', 'rating', 'created_at')
    list_filter = ('created_at', 'post')
    search_fields = ('author', 'text', 'post__title')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'posts_count')
    search_fields = ('name',)

    def posts_count(self, obj):
        return obj.posts.count()
    posts_count.short_description = "📝 Постов"


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'posts_count')
    search_fields = ('name',)

    def posts_count(self, obj):
        return obj.posts.count()
    posts_count.short_description = "📝 Постов"


@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'name', 'completed_today', 'streak', 'total_completed')
    list_filter = ('completed_today',)
    search_fields = ('name', 'user__username')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'tech_stack', 'created_at')
    search_fields = ('title', 'description', 'tech_stack')
    list_filter = ('created_at', 'tech_stack')