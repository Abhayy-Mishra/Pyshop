from django.shortcuts import render
from .models import Product
from django.core.paginator import  Paginator
# Create your views here.

def index(request):
    product_objects = Product.objects.all()
    #Search code:
    item_name = request.GET.get('item_name')
    if item_name != None:
        product_objects = product_objects.filter(title__icontains=item_name)
    #paginator code:
    paginator = Paginator(product_objects, 4)
    page = request.GET.get('page')
    products = paginator.get_page(page)
    
    return render(request,'shop/index.html',{'product_objects':product_objects})

    