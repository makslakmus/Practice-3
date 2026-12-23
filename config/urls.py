from django.urls import path
from greeting.views import home

urlpatterns = [
    path("", home, name="home"),
]
