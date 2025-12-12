from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def about(request):
    return render(request,"about.html")
def contact(request):
    return HttpResponse("this is contact view")
def login(request):
    return render(request,"login.html")
def Home(request):
    return render(request,"Home.html")
