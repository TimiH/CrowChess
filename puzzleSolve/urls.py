from django.urls import path
from . import views

app_name = "puzzleSolve"

urlpatterns = [
    path("", views.index, name="index"),
    path("get_puzzle/", views.get_puzzle, name="get_puzzle"),
]
