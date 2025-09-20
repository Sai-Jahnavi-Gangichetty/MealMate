from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from .models import Customer
from .models import Restaurant

# Create your views here.

def index(request):
    return render(request, 'index.html')

def open_signin(request):
    return render(request, 'signin.html')

def open_signup(request):
    return render(request, 'signup.html')

def signup(request):
    #return HttpResponse("Received")
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        address = request.POST.get('address')

        try:
            Customer.objects.get(username = username)
            return HttpResponse("Entered user already exsists")
        
        except:
            Customer.objects.create(username = username,
                                password = password,
                                email = email,
                                mobile = mobile,
                                address = address)
            return render(request, "signin.html")
    
def signin(request):
    #return HttpResponse("Received")
    try:
        if request.method == 'POST':
            username = request.POST.get('username')
            password = request.POST.get('password')
            if username == "admin":
                Customer.objects.get(username = username, password = password)
                return render(request, "admin_page.html")
            else:
                return render(request, "customer_page.html")

    except Exception:
        return HttpResponse("Login failed")

def restaurant_page(request):
    #return HttpResponse("You can add restaurants here")
    return render(request,"add_restaurant.html")

def new_restaurant(request):
    #return HttpResponse("Added")
    if request.method == 'POST':
        name = request.POST.get('name')
        picture = request.POST.get('picture')
        cuisine = request.POST.get('cuisine')
        rating = request.POST.get('rating')

        Restaurant.objects.create(name=name, 
                                  picture=picture, 
                                  cuisine=cuisine,
                                rating=rating)

        restaurants = Restaurant.objects.all()
        return render(request, 'show_restaurants.html', {"restaurants": restaurants})

    return HttpResponse("Invalid request")

def update_restaurant_page(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    return render(request, 'update_restaurant_page.html', {"restaurant": restaurant})

def open_update_menu(request, restaurant_id):
    return HttpResponse("Working")
