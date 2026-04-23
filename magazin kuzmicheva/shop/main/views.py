from django.shortcuts import render
from .models import Category, Tovar

def index(req):
    products = Tovar.objects.all()
    categories = Category.objects.all()
    return render(req, 'index.html', {'tovary': products, 'kategorii': categories})

def category(req, id_cat):
    categories = Category.objects.all()
    products =  Tovar.objects.filter(kat_id = id_cat)
    return render(req, 'index.html', {'tovary': products, 'kategorii': categories})

def about(req):
    categories = Category.objects.all()
    return render(req, 'about.html', {'kategorii':categories})

def contacts(req):
    categories = Category.objects.all()
    return render(req, 'contacts.html', {'kategorii':categories}) 

def blog(req):
    categories = Category.objects.all()
    return render(req, 'blog.html', {'kategorii':categories}) 