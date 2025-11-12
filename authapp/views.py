from django.shortcuts import render,redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from .forms import RegistrationForm
from  django.contrib.auth.models import User

# Create your views here.

def register_view(request):
    if request.method =='POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = User.objects.create_user(username=username,password=password)
            login(request,user)
            return redirect('home')
    else:
        form = RegistrationForm()
    return render(request,'accounts/register.html',{'form':form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            next_url =request.POST.get('next') or request.GET.get('next') or 'home'
            return redirect(next_url) 
            # return redirect('home')
        else:
            return render(request, 'accounts/login.html', {'error': 'Invalid username or password'})
    return render(request, 'accounts/login.html')
    
    
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')
    else:
        return redirect('home')
   

@login_required
def home_view(request):
    return render(request, 'accounts/home.html')

# protected class-based view
class ProtectedView(LoginRequiredMixin, View):
    login_url = '/login/'  # URL to redirect to for login
    redirect_field_name = 'redirect_to'  # Query parameter for the redirect URL

    def get(self, request):
        return render(request, 'accounts/protected.html')
