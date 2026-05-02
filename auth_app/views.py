from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from .middlewares import auth, guest
# Create your views here.

#methods for login, logout, register, profile, etc. will go here
@guest
def register_view(request):
    if request.method == 'POST':
        # Handle registration logic here
        form = UserCreationForm(request.POST)   # create a form instance with the POST data
        if form.is_valid():             # check if the form is valid
            user = form.save()                # save the user to the database
            login(request, user)         # log the user in after registration
            return redirect ('dashboard')  # redirect to the dashboard after successful registration
    else:
        initial_data = {'username':'', 'password1':'', 'password2':''}
        form = UserCreationForm(initial=initial_data)
    return render(request, 'auth/register.html', {'form': form})

@guest
def login_view(request):
    if request.method == 'POST':
        # Handle login logic here
        form = AuthenticationForm(request, data=request.POST)  # create a form instance with the POST data
        if form.is_valid():             # check if the form is valid
            user = form.get_user()               # get the user from the form
            login(request, user)         # log the user in after registration
            return redirect ('dashboard')  # redirect to the dashboard after successful registration
    else:
        initial_data = {'username':'', 'password':''}
        form = AuthenticationForm(initial=initial_data)
    return render(request, 'auth/login.html', {'form': form})

@auth
def dashboard_view(request):
    return render(request, 'dashboard.html')


def logout_view(request):
    logout(request)        # log the user out
    return redirect('login')  # redirect to the login page after logout
