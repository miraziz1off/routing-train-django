from django.shortcuts import render

# Create your views here.
def profile(request):
    template = 'users/profile.html'
    return render(request, template)


def login(request):
    template = 'users/login.html'
    return render(request, template)


def register(request):
    template = 'users/register.html'
    return render(request, template)