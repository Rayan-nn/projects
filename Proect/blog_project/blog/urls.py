from django.urls import path
from . import views

urlpatterns = [
    path("", views.article_list, name="list"),
    path("article/<int:id>/", views.article_detail, name="detail"),
    path("create/", views.create_article, name="create"),
    path("edit/<int:id>/", views.edit_article, name="edit"),
    path("delete/<int:id>/", views.delete_article, name="delete"),
    path("register/", views.register, name="register"),
]


