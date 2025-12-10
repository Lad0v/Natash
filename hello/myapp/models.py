

from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    GENDER_CHOICES = [
        ('male', 'Мужчина'),
        ('female', 'Женщина'),
        ('other', 'Другое'),
    ]
    CITY_CHOICES = [
        ('almaty', 'Алматы'),
        ('astana', 'Астана'),
        ('shymkent', 'Шымкент'),
        ('karaganda', 'Караганда'),
        ('other', 'Другое'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)

    birth_date = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)

    languages = models.JSONField(default=list)

    bio = models.TextField(blank=True)
    city = models.CharField(
        max_length=50,
        choices=CITY_CHOICES,
        blank=True,
    )

    agree = models.BooleanField(default=False)  # согласие с правилами

    def __str__(self):
        return f"{self.first_name} {self.last_name}"



# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title



class Article(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    created = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title
#-------------------------------1:1

class SimpleUser(models.Model):
    name = models.CharField(max_length=30)

    def __str__(self):
        return self.name


class Account(models.Model):
    login = models.CharField(max_length=30)
    password = models.CharField(max_length=30)

    # Связь 1:1
    user = models.OneToOneField(SimpleUser, on_delete=models.CASCADE, primary_key=True)

    def __str__(self):
        return self.login

#----------------------1:N


class Company(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Product(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    price = models.IntegerField()

    def __str__(self):
        return f"{self.name} — {self.company.name}"
