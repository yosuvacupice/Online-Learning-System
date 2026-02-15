from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import StudentRegisterForm


# -----------------------
# Register View
# -----------------------
def register_view(request):
    if request.method == 'POST':
        form = StudentRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = StudentRegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


# -----------------------
# Login View
# -----------------------
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    # Add custom attributes to fields
    form.fields['username'].widget.attrs.update({
        'required': True,
        'placeholder': 'Enter username'
    })

    form.fields['password'].widget.attrs.update({
        'required': True,
        'placeholder': 'Enter password',
        'id': 'passwordField'
    })

    return render(request, 'accounts/login.html', {'form': form})


# -----------------------
# Logout View
# -----------------------
def logout_view(request):
    logout(request)
    return redirect('login')
