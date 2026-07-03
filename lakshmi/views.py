from django.shortcuts import render
from django.http import HttpResponse
from .models import post




def home(request):
    posts=post.objects.all()
    return render(request, 'lakshmi/home.html',{
        'posts':posts
    })

def about(request):
    return render(request, 'lakshmi/about.html',{'title':'gggggg'})
def gallery(request):
    return render(request, 'lakshmi/gallery.html')

def faq(request):
    return render(request, 'lakshmi/faq.html',{'title':'aaaaa'})
def er(request):
    return render(request, 'lakshmi/er.html',{'title':'ylo'})

def soon(request):
    return render(request, 'lakshmi/soon.html',{'title':'soon'})

def profile(request):
    return render(request, 'lakshmi/profile.html',{'title':'profile'})






