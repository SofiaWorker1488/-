from django.contrib import admin
from django.urls import path
from main import views

# Create your views here.


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index),
    path('category/<int:id_cat>', views.category),
    path('about', views.about),
    path('contacts', views.contacts),
    path('blog', views.blog)
]