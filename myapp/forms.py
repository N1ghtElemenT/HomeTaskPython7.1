from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['first_name', 'last_name', 'email', 'phone', 'notes']
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 3}),
        }


class RegistrationForm(forms.Form):
    GENDER_CHOICES = [
        ('male', 'Чоловіча'),
        ('female', 'Жіноча'),
        ('other', 'Інша'),
    ]

    first_name = forms.CharField(label='Ім’я', max_length=50, widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(label='Прізвище', max_length=50, widget=forms.TextInput(attrs={'class': 'form-control'}))
    age = forms.IntegerField(label='Вік', min_value=1, max_value=120, widget=forms.NumberInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(label='Email', widget=forms.EmailInput(attrs={'class': 'form-control'}))
    gender = forms.ChoiceField(label='Стать', choices=GENDER_CHOICES, widget=forms.Select(attrs={'class': 'form-select'}))
    address = forms.CharField(
        label='Адреса для доставки товару',
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3})
    )
    subscribe = forms.BooleanField(
        label='Бажаєте підписатися на новини нашого інтернет-магазину?',
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )