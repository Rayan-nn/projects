from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from .models import Article
from .forms import ArticleForm, RegisterForm

def article_list(request):
    articles = Article.objects.all()
    return render(request, "article_list.html", {"articles": articles})


def article_detail(request, id):
    article = get_object_or_404(Article, id=id)
    return render(request, "article_detail.html", {"article": article})


@login_required
def create_article(request):
    if request.method == "POST":
        form = ArticleForm(request.POST)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            return redirect("/")
    else:
        form = ArticleForm()

    return render(request, "article_form.html", {"form": form})


@login_required
def edit_article(request, id):
    article = get_object_or_404(Article, id=id)

    if article.author != request.user:
        return redirect("/")

    if request.method == "POST":
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect("/")
    else:
        form = ArticleForm(instance=article)

    return render(request, "article_form.html", {"form": form})


@login_required
def delete_article(request, id):
    article = get_object_or_404(Article, id=id)

    if article.author == request.user:
        article.delete()

    return redirect("/")


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("/")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


