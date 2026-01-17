from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.models import User
from .models import Todo
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache

# Create your views here.
@never_cache
@login_required(login_url="/login")
def home(request):
    if request.method == "POST":
        title = request.POST.get("todo_title")
        todo = Todo.objects.create(title=title,user=request.user)
        todo.save()
    todos = Todo.objects.filter(user=request.user).order_by('-date')
    return render(request,"home.html",{"todos" : todos})

@never_cache
def update_todo(request,id):
    todo = get_object_or_404(Todo,id=id,user=request.user)
    if request.method == 'POST':
        todo.done = 'done' in request.POST
        todo.save()
    return redirect('/')
 
def signup(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        username = request.POST.get('username')
        password  = request.POST.get('password')
        newuser = User.objects.create_user(username,email,password)
        newuser.save() 
        return redirect("login")
    return render(request,"signup.html",{"page_name":"signup"})


def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password  = request.POST.get('password')
        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user) 
            return redirect("/")
        else:
            return redirect("/login")
    return render(request,'login.html',{"page_name":"login"})

@never_cache
def delete_todo(request,id) :
    todo = get_object_or_404(Todo,id=id,user=request.user)
    todo.delete()
    return redirect('/')

def signout(request):
    logout(request)
    return redirect("/login")