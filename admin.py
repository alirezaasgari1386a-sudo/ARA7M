from django.contrib import admin
from .models import Article, Category, Profile
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "author", "status", "created_at")
    list_filter = ("status", "category")
    search_fields = ("title", "summary", "content")
    prepopulated_fields = {"slug": ("title",)}
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
admin.site.register(Profile)
admin.site.site_header = "مدیریت ARA7"
admin.site.site_title = "ARA7"
admin.site.index_title = "مدیریت دانش‌نامه"
