from django.shortcuts import render
from products.models import Product
# Create your views here.

def home(request):
    products = Product.objects.all().order_by("-id")
    return render(request, "home.html", {
        "products": products
    })
