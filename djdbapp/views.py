from django.shortcuts import render
from djdbapp.models import *

# Create your views here.
def home(request):
    return render(request, 'home.html')

def categories(request):
    data = Categories.objects.all()
    context = {
        'categories': data
    }
    return render(request, 'categories.html', context)

def products(request):
    data = Products.objects.all()
    context = {
        'products': data
    }
    return render(request, 'products.html', context)

def category_products(request, catid):
    data = Products.objects.filter(pr_category_id=catid)
    context = {
        'products': data
    }
    return render(request, 'category_products.html', context)

def customers(request):
    data = Customers.objects.all()
    context = {
        'customers': data
    }
    return render(request, 'customers.html', context)

def custorders(request, custid):
    print(f"cust-orders: custid: {custid}")
    data = Orders.objects.filter(ord_customer_id=custid)
    context = {
        'orders': data
    }
    return render(request, 'custorders.html', context)

def orders(request):
    data = Orders.objects.all()
    context = {
        'orders': data
    }
    return render(request, 'orders.html', context)

def orderdetails(request,orderid):
    data = OrderDetails.objects.filter(od_order_id=orderid).select_related('od_product')
    for od in data:
        od.linetotal = od.quantity * od.od_unit_price
    print(f"order-details: {data}")
    context = {
        'odetails': data
    }
    return render(request, 'orderdetails.html', context)