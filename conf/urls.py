from django.urls import path,include
from django.shortcuts import render


def home_page(request):
    return render(request, 'home_page.html')

def contacts(request):
    return render(request, 'contacts.html')

def profile(request):
    return render(request, 'profile.html')



urlpatterns = [
    path('', home_page),
    path('contacts/', contacts),
    path('profile/', profile)
]
