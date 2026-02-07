
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='index'),
    path('loginpage/',views.loginpage,name='login'),
    path('buying/',views.buying,name='buy'),
    path('service/',views.service,name='srevices'),
    path('land/',views.land,name='land'),

]