from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate ,login, logout
from django.contrib.auth.decorators import login_required
# Create your views here.

def login_view(request):
    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        if not User.objects.filter(username=username).exists():
            messages.error(request, "Invalid Username")
            return redirect('login')

        user = authenticate(username=username , password=password)

        if user is None:
            messages.error(request, "Invalid Password")
            return redirect('login')

        else:
            login(request,user)
            return redirect('home')



    return render(request, 'user/login.html')

def logout_view(request):
    logout(request)
    return render(request, 'user/login.html')



def register_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()

        # Check for empty fields
        if not first_name or not last_name or not username or not email or not password:
            messages.error(request, "All fields are required")
            return redirect('register')

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )
        messages.success(request, "Account Created Successfully!")
        return redirect('login')

    return render(request, 'user/register.html')

@login_required(login_url ='/login/')
def home(request):
    return render (request, 'user/home.html')