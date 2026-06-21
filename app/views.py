from django.shortcuts import render, redirect
from .models import Contact, Product 
from django.core.paginator import Paginator
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm as userCreationForm
from django.contrib.auth import authenticate, login, logout 
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.db.models import Q

def home(request):
    product_info = Product.objects.all()
    print(product_info) 
    return render(request, 'app/home.html', {'product_info': product_info})    

def findproduct(request):
    if request.method == 'POST':
        x = request.POST.get('prod-search')
        # print(x)
        matching_products = Product.objects.filter(Q(product_name__icontains=x)| Q(product_description__icontains=x))
        # print(matching_products)
        if matching_products.exists():
            return render(request, 'app/home.html', {'product_info': matching_products, 'search_query': x})
        else:
            return render(request, 'app/home.html', {'product_info': matching_products, 'search_query': x, 'error': 'No matching products found.'})
            
    else:
        return redirect('home') 

# Create your views here.
@login_required(login_url='loginuser')
def products(request):
    myproducts = Product.objects.all()
    print(myproducts)
    paginator = Paginator(myproducts, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'app/products.html', {'page_obj': page_obj})


def contact(request):   
    if request.method == 'GET':
        return render(request, 'app/contact.html')
    else:
        a = request.POST.get('name')
        b = request.POST.get('email')
        c = request.POST.get('message')
        new_data = Contact(name=a, email=b, message=c)
        new_data.save()
        return render(request, 'app/contact.html',{'x': 'Message sent successfully!'})

    
def loginuser(request):
    if request.method == 'GET':
        return render(request, 'app/loginuser.html', {'form': AuthenticationForm()})
    else:
        a = request.POST.get('username')
        b = request.POST.get('password')
        user = authenticate(request, username=a, password=b)
        if user is None:
             return render(request, 'app/loginuser.html', {'form': AuthenticationForm(), 'error': 'Invalid username or password.'})
        else:
            login(request, user)
            return redirect('home')

def registeruser(request):
    if request.method == 'GET':
        return render(request, 'app/registeruser.html', {'form': userCreationForm()})    
    else:
        a = request.POST.get('username')
        b = request.POST.get('password1')
        c = request.POST.get('password2')
        if b != c: #check if the two passwords dont match
            return render(request, 'app/registeruser.html', {'form': userCreationForm(), 'error': 'Passwords do not match.'})
        else: #passwords match, check if the username already exists
            if User.objects.filter(username=a).exists():
                return render(request, 'app/registeruser.html', {'form': userCreationForm(), 'error': 'Username already exists.'})
            else: #username does not exist, create the user
                new_user = User.objects.create_user(username=a, password=b)
                new_user.save()
                login(request, new_user)
                return redirect('loginuser')
        
def logoutuser(request):
    if request.method == 'GET':
        logout(request)
        return redirect('home')
    