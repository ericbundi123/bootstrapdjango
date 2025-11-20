from django.urls import path
from chatgptapp import views
urlpatterns = [
path('',views.home,name='home'),
    path('services/',views.services,name='my_services'),
    path('products/',views.products,name='my_products'),
    path('contacts/',views.contact,name='my_contact'),
    path('gallery/',views.gallery,name='my_gallery'),
    path('aboutUs/',views.about,name='my_aboutUs'),




]