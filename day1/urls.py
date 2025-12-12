from django.urls import path
from .views import about,contact,login,Home
urlpatterns =[
    path("about/",about),
    path("contact/",contact),
    path("login/",login),
    path("Home/",Home),
]