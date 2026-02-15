from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class StudentRegisterForm(UserCreationForm):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'required': True,
            'placeholder': 'Enter your email'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

        widgets = {
            'username': forms.TextInput(attrs={
                'required': True,
                'pattern': '^[a-zA-Z0-9_]+$',
                'title': 'Only letters, numbers and underscore allowed',
                'placeholder': 'Enter username'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['password1'].widget.attrs.update({
            'required': True,
            'minlength': 8,
            'placeholder': 'Minimum 8 characters'
        })

        self.fields['password2'].widget.attrs.update({
            'required': True,
            'minlength': 8,
            'placeholder': 'Re-enter password'
        })
