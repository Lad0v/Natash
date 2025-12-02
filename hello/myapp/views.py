from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Article
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate
from .models import UserProfile
from .forms import RegistrationForm
# Create your views here.

# class ArticleListView(ListView):
#     model = Article
#     template_name = 'core/article_list.html'
#     context_object_name = 'articles'
#
# class ArticleDetailView(DetailView):
#     model = Article
#     template_name = 'core/article_detail.html'
#
# class ArticleCreateView(CreateView):
#     model = Article
#     fields = ['title', 'body']
#     template_name = 'core/article_form.html'
#     success_url = reverse_lazy('article_list')
#
# class ArticleUpdateView(UpdateView):
#     model = Article
#     fields = ['title', 'body']
#     template_name = 'core/article_form.html'
#     success_url = reverse_lazy('article_list')
#
# class ArticleDeleteView(DeleteView):
#     model = Article
#     template_name = 'core/article_confirm_delete.html'
#     success_url = reverse_lazy('article_list')



def home(request):
    data = {"name": "Алиса", "age": 20}
    return render(request, 'home.html', data)

def about(request):
    items = ["Django", "Flask", "FastAPI"]
    return render(request, 'about.html', {"items": items})

def article_detail(request, article_id):
    context = {"article_id": article_id}
    return render(request, 'article.html', context)



def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            password = form.cleaned_data['password']
            email = form.cleaned_data['email']

            # 1. создаём User
            user = User.objects.create_user(
                username=email,   # можно использовать email как логин
                email=email,
                password=password
            )

            # 2. создаём профиль
            profile = form.save(commit=False)
            profile.user = user
            profile.languages = form.cleaned_data['languages']
            profile.save()

            # 3. логиним
            login(request, user)
            return redirect('profile', user_id=profile.id)
    else:
        form = RegistrationForm()

    return render(request, 'register.html', {'form': form})

def profile(request, user_id):
    user_profile = get_object_or_404(UserProfile, id=user_id)
    return render(request, 'profile.html', {'user': user_profile})


def user_list(request):
    users = UserProfile.objects.all()
    return render(request, 'user_list.html', {'users': users})


def user_detail(request, user_id):
    profile = get_object_or_404(UserProfile, id=user_id)
    return render(request, 'user_detail.html', {'user': profile})


def user_edit(request, user_id):
    profile = get_object_or_404(UserProfile, id=user_id)
    form = RegistrationForm(instance=profile)

    if request.method == 'POST':
        form = RegistrationForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('user_detail', user_id=profile.id)

    return render(request, 'user_edit.html', {'form': form, 'user': profile})




def user_delete(request, user_id):
    profile = get_object_or_404(UserProfile, id=user_id)

    if request.method == 'POST':
        profile.delete()
        return redirect('user_list')

    return render(request, 'user_delete.html', {'user': profile})


