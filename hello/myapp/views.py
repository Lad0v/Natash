from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def index (request):
    return HttpResponse("Hello world! This me first project on Django")
def about (request):
    return HttpResponse("<h1>О Нас</h1>")
def contact (request):
    return HttpResponse("<h1>Контакты</h1>")
def home (request):
    return HttpResponse("<h1>Главная</h1>")