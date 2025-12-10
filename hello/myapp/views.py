from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Article
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate
from .models import UserProfile
from .forms import RegistrationForm

from .models import SimpleUser, Account
from .models import Company, Product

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


#----------------------------------------------------------------------------



def simple_user_list(request):
    users = SimpleUser.objects.all()
    return render(request, 'simple_user_list.html', {'users': users})

def simple_user_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        login = request.POST.get('login')
        password = request.POST.get('password')

        simple = SimpleUser.objects.create(name=name)

        Account.objects.create(
            user=simple,
            login=login,
            password=password
        )

        return redirect('simple_user_list')

    return render(request, 'simple_user_create.html')


def simple_user_detail(request, user_id):
    simple = get_object_or_404(SimpleUser, id=user_id)
    return render(request, 'simple_user_detail.html', {'user': simple, 'account': simple.account})


def simple_user_edit(request, user_id):
    simple = get_object_or_404(SimpleUser, id=user_id)

    if request.method == 'POST':
        simple.name = request.POST.get('name')
        simple.save()

        simple.account.login = request.POST.get('login')
        simple.account.password = request.POST.get('password')
        simple.account.save()

        return redirect('simple_user_detail', user_id=simple.id)

    return render(request, 'simple_user_edit.html', {
        'user': simple,
        'account': simple.account
    })


def simple_user_delete(request, user_id):
    simple = get_object_or_404(SimpleUser, id=user_id)

    if request.method == 'POST':
        simple.delete()
        return redirect('simple_user_list')

    return render(request, 'simple_user_delete.html', {'user': simple})


#############################################################################################################



def company_list(request):
    companies = Company.objects.all()
    return render(request, 'company_list.html', {'companies': companies})


def company_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        Company.objects.create(name=name)
        return redirect('company_list')

    return render(request, 'company_create.html')




def company_detail(request, company_id):
    company = get_object_or_404(Company, id=company_id)
    products = company.product_set.all()  # важный момент из лекции
    return render(request, 'company_detail.html', {
        'company': company,
        'products': products
    })




def company_edit(request, company_id):
    company = get_object_or_404(Company, id=company_id)

    if request.method == 'POST':
        company.name = request.POST.get('name')
        company.save()
        return redirect('company_detail', company_id=company.id)

    return render(request, 'company_edit.html', {'company': company})




def company_delete(request, company_id):
    company = get_object_or_404(Company, id=company_id)

    if request.method == 'POST':
        company.delete()
        return redirect('company_list')

    return render(request, 'company_delete.html', {'company': company})




def product_create(request, company_id):
    company = get_object_or_404(Company, id=company_id)

    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')

        Product.objects.create(
            company=company,
            name=name,
            price=price
        )

        return redirect('company_detail', company_id=company.id)

    return render(request, 'product_create.html', {
        'company': company
    })





def product_edit(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.price = request.POST.get('price')
        product.save()

        return redirect('company_detail', company_id=product.company.id)

    return render(request, 'product_edit.html', {'product': product})






def product_delete(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        company_id = product.company.id
        product.delete()
        return redirect('company_detail', company_id=company_id)

    return render(request, 'product_delete.html', {'product': product})
