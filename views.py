from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q
from django.contrib.auth.models import User
from .models import Article, Category, Profile
from .forms import RegisterForm, ProfileForm, ArticleForm

def home(request):
    articles = Article.objects.filter(status="published").select_related("category", "author")
    q = request.GET.get("q", "").strip()
    if q:
        articles = articles.filter(Q(title__icontains=q) | Q(summary__icontains=q) | Q(content__icontains=q) | Q(category__name__icontains=q))
    category = request.GET.get("category")
    if category:
        articles = articles.filter(category__slug=category)
    return render(request, "library/home.html", {
        "articles": articles, "categories": Category.objects.all(), "query": q,
        "active_category": category, "latest_count": Article.objects.filter(status="published").count()
    })

def article_detail(request, slug):
    article = get_object_or_404(Article.objects.select_related("category", "author"), slug=slug, status="published")
    return render(request, "library/article_detail.html", {"article": article})

def register(request):
    if request.user.is_authenticated: return redirect("profile")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "حساب کاربری شما ساخته شد.")
        return redirect("profile")
    return render(request, "registration/register.html", {"form": form})

@login_required
def profile(request):
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, instance=profile_obj, initial={"first_name": request.user.first_name, "last_name": request.user.last_name})
    if request.method == "POST" and form.is_valid():
        obj = form.save()
        request.user.first_name = form.cleaned_data["first_name"]
        request.user.last_name = form.cleaned_data["last_name"]
        request.user.save()
        messages.success(request, "پروفایل به‌روزرسانی شد.")
        return redirect("profile")
    return render(request, "registration/profile.html", {"form": form})

def staff_required(view):
    return login_required(user_passes_test(lambda u: u.is_staff)(view))

@staff_required
def editor(request):
    articles = Article.objects.select_related("category", "author")
    return render(request, "library/editor.html", {"articles": articles})

@staff_required
def article_create(request):
    form = ArticleForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        article = form.save(commit=False)
        article.author = request.user
        article.save()
        messages.success(request, "مقاله ذخیره شد.")
        return redirect("editor")
    return render(request, "library/article_form.html", {"form": form, "heading": "افزودن مطلب"})

@staff_required
def article_edit(request, pk):
    article = get_object_or_404(Article, pk=pk)
    form = ArticleForm(request.POST or None, instance=article)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "مقاله ویرایش شد.")
        return redirect("editor")
    return render(request, "library/article_form.html", {"form": form, "heading": "ویرایش مطلب"})

@staff_required
def article_delete(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == "POST":
        article.delete()
        messages.success(request, "مقاله حذف شد.")
        return redirect("editor")
    return render(request, "library/article_confirm_delete.html", {"article": article})
