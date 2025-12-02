from django import forms
from .models import UserProfile
from django.contrib.auth.models import User


class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    languages = forms.MultipleChoiceField(
        choices=[
            ('python', 'Python'),
            ('js', 'JavaScript'),
            ('java', 'Java'),
            ('cpp', 'C++'),
            ('go', 'Go'),
        ],
        widget=forms.CheckboxSelectMultiple
    )


    class Meta:
        model = UserProfile
        fields = [
            'first_name', 'last_name', 'email',
            'birth_date', 'gender', 'languages',
            'bio', 'city', 'agree'
        ]
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
            'gender': forms.RadioSelect,
            'city': forms.Select,
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm = cleaned_data.get('confirm_password')

        if password != confirm:
            raise forms.ValidationError("Пароли не совпадают!")

        return cleaned_data
