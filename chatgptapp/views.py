from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')
def services(request):
    return render(request,'services.html')

def products(request):
    return render(request,'products.html')
def contact(request):
    return render(request,'contact.html')
def gallery(request):
    return render(request,'gallery.html')
def about(request):
    return render(request,'aboutUs.html')

