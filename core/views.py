# core/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from .models import Transaction, Category, SavingGoal, BlogPost
from .forms import TransactionForm, SavingGoalForm, CategoryForm
from datetime import datetime, timedelta
from django.utils.text import slugify
from .forms import BlogPostForm
from .models import BlogPost

def index(request):
    # public landing or redirect to dashboard if logged
    if request.user.is_authenticated:
        return redirect("core:dashboard")
    posts = BlogPost.objects.filter(published=True)[:3]
    return render(request, "core/index.html", {"posts": posts})

@login_required
def dashboard(request):
    user = request.user
    # simple aggregations
    total_income = user.transactions.filter(type="income").aggregate(total=Sum("amount"))["total"] or 0
    total_expense = user.transactions.filter(type="expense").aggregate(total=Sum("amount"))["total"] or 0
    balance = total_income - total_expense

    # last 7 days for simple chart
    today = datetime.now().date()
    dates = [today - timedelta(days=i) for i in range(6, -1, -1)]
    daily = []
    for d in dates:
        day_sum = user.transactions.filter(date__date=d, type="expense").aggregate(total=Sum("amount"))["total"] or 0
        daily.append(float(day_sum))

    top_categories = user.categories.all()[:6]
    saving_goals = user.saving_goals.all()

    context = {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": balance,
        "daily": daily,
        "dates": [d.strftime("%Y-%m-%d") for d in dates],
        "top_categories": top_categories,
        "saving_goals": saving_goals,
    }
    return render(request, "core/dashboard.html", context)

@login_required
def transactions(request):
    qs = request.user.transactions.all()
    return render(request, "core/transactions.html", {"transactions": qs})

@login_required
def add_transaction(request):
    if request.method == "POST":
        form = TransactionForm(request.POST)
        if form.is_valid():
            t = form.save(commit=False)
            t.user = request.user
            t.save()
            return redirect("core:transactions")
    else:
        form = TransactionForm()
    return render(request, "core/add_transaction.html", {"form": form})

@login_required
def savings(request):
    goals = request.user.saving_goals.all()
    if request.method == "POST":
        form = SavingGoalForm(request.POST)
        if form.is_valid():
            g = form.save(commit=False)
            g.user = request.user
            g.save()
            return redirect("core:savings")
    else:
        form = SavingGoalForm()
    return render(request, "core/savings.html", {"goals": goals, "form": form})


def create_blogpost(request):
    if request.method == "POST":
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)

            # Remplissage automatique de published_at si "published=True"
            if post.published and not post.published_at:
                from django.utils import timezone
                post.published_at = timezone.now()

            post.save()
            return redirect("core:blog")
    else:
        form = BlogPostForm()

    return render(request, "core/create_blogpost.html", {"form": form})


def blog_list(request):
    posts = BlogPost.objects.filter(published=True)
    return render(request, "core/blog.html", {"posts": posts})


def post_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, published=True)
    return render(request, "core/post_detail.html", {"post": post})


@login_required
def profile(request):
    # minimal
    categories = request.user.categories.all()
    return render(request, "core/profile.html", {"categories": categories})

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("core:dashboard")
    else:
        form = UserCreationForm()

    return render(request, "core/registration/register.html", {"form": form})

from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login as auth_login
from django.contrib import messages

def login_view(request):
    if request.user.is_authenticated:
        return redirect("core:dashboard")

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect(request.GET.get("next") or "core:dashboard")
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect")
    else:
        form = AuthenticationForm()

    return render(request, "login.html", {"form": form})
