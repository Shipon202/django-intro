from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("Hello, welcome to the Home Page!")
def about(request):
    return HttpResponse("Hello, welcome to the about Page!")
