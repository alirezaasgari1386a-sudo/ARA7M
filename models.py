from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=80, unique=True, verbose_name="نام دسته")
    slug = models.SlugField(max_length=100, unique=True, allow_unicode=True)
    description = models.CharField(max_length=240, blank=True, verbose_name="توضیح کوتاه")
    class Meta:
        ordering = ["name"]
        verbose_name = "دسته‌بندی"
        verbose_name_plural = "دسته‌بندی‌ها"
    def __str__(self): return self.name

class Article(models.Model):
    STATUS_CHOICES = [("draft", "پیش‌نویس"), ("published", "منتشرشده")]
    title = models.CharField(max_length=220, verbose_name="عنوان")
    slug = models.SlugField(max_length=240, unique=True, allow_unicode=True, blank=True)
    summary = models.CharField(max_length=320, verbose_name="خلاصه")
    content = models.TextField(verbose_name="متن مقاله")
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="articles", verbose_name="دسته‌بندی")
    author = models.ForeignKey(User, on_delete=models.PROTECT, related_name="ara7_articles")
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="draft", verbose_name="وضعیت")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ["-created_at"]
        verbose_name = "مقاله"
        verbose_name_plural = "مقاله‌ها"
    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title, allow_unicode=True)[:220] or "article"
            candidate, n = base, 2
            while Article.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate, n = f"{base}-{n}", n + 1
            self.slug = candidate
        super().save(*args, **kwargs)
    def get_absolute_url(self): return reverse("article_detail", kwargs={"slug": self.slug})
    def __str__(self): return self.title

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    bio = models.CharField(max_length=240, blank=True, verbose_name="درباره من")
    def __str__(self): return f"پروفایل {self.user.username}"
