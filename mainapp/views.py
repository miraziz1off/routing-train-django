from django.shortcuts import render

# Create your views here.
def home(request):
    template = 'mainapp/home.html'
    return render(request, template)


def about(request):
    template = 'mainapp/about.html'
    return render(request, template)


def contact(request):
    template = 'mainapp/contact.html'
    return render(request, template)