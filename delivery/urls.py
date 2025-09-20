from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('',views.index),
    path('open_signin/', views.open_signin, name='open_signin'),
    path('open_signup/', views.open_signup, name='open_signup'),
    path('signup', views.signup, name = 'signup'),
    path('signin',views.signin, name= 'signin'),
    path('restaurant_page/',views.restaurant_page, name = 'restaurant_page'),
    path('new_restaurant/',views.new_restaurant,name='new_restaurant'),
    path('update_restaurant_page/''<int:restaurant_id>',views.update_restaurant_page,name ='update_restaurant_page'),
    path('open_update_menu/<int:restaurant_id>', views.open_update_menu, name='open_update_menu')

]
