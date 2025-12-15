# core/urls.py
from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.index, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("transactions/", views.transactions, name="transactions"),
    path("transactions/add/", views.add_transaction, name="add_transaction"),
    path("savings/", views.savings, name="savings"),
    path("blog/create/", views.create_blogpost, name="create_blogpost"),
    path("blog/<slug:slug>/", views.post_detail, name="post_detail"),
    path("blog/", views.blog_list, name="blog"),
    path("profile/", views.profile, name="profile"),
]
