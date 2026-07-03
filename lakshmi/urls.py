from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='lakshmi-home'),
    path('about/', views.about, name='lakshmi-about'),
    path('gallery/', views.gallery, name='lakshmi-gallery'),
    path('faq/', views.faq, name='lakshmi-faq'),
    path('er/', views.er, name='lakshmi-er'),
    path('soon/', views.soon, name='lakshmi-soon'),
    path('profile/', views.profile, name='lakshmi-profile'), 
]