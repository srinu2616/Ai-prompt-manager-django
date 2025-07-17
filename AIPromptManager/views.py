from django.shortcuts import render, redirect
from django.http import HttpResponse

from AIPromptManager.forms import RegistrationForm
from django.contrib.auth import authenticate,login

def landingpage(request):
    return render (request,'landing_page.html')

def register(request):
    form = RegistrationForm()
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            
            return redirect('signin')
    return render(request, 'register.html', {'form': form})


def signin(request):
    if request.method == 'POST':
        username = request.POST['uname']
        password = request.POST['pwd']
        u = authenticate(username=username, password=password)
        if u is not None:
            login(request, u)
            return redirect('dashboard') 
        else:
           
            return render(request, 'signin.html', {'error': 'Invalid username or password'})
    return render(request, 'signin.html', {})