from django.shortcuts import render,redirect
from .models import Posts
from .import models
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login,logout


def index(request):
    return render(request, 'index.html')

def login(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        password = request.POST.get('password')
        user = authenticate(request, username=name,password=password)
        if user is not None:
            auth_login(request,user)
            return redirect('home')
        else:
            return redirect('/login')
    return render(request, 'login.html')

def signup(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=name).exists():
            return render(request,'signup.html',{'error': 'Username already exists'})
        
        newUser = User.objects.create_user(username=name,email=email,password=password)
        newUser.save()
        return redirect('/login')
    return render(request, 'signup.html')

def home(request):
    context = {
        'posts' : Posts.objects.all()
    }
    return render(request, 'home.html',context )

def newpost(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        newpost = models.Posts(title=title,content=content,author=request.user)
        newpost.save()
        return redirect('/home')
    return render(request,'newpost.html')

def mypost(request):

    context ={'posts':Posts.objects.filter(author= request.user)}
    return render(request,'mypost.html',context)

def signout(request):
    logout(request)
    return redirect('/login') 


def delete_post(request,post_id):
    if request.method == "POST":
        post = Posts.objects.get(id=post_id)
        post.delete()
        return redirect('/mypost')
    return redirect('/mypost')
