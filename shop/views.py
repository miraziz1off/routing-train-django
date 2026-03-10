from django.shortcuts import render

# Create your views here.
def products(request):
    template = 'shop/products.html'
    return render(request, template)


def product_detail(request):
    template = 'shop/product_detail.html'
    return render(request, template)


def cart(request):
    template = 'shop/cart.html'
    return render(request, template)