from django.urls import path
from . import views

urlpatterns = [

    path('', views.home),

    path('about/', views.about),

    path('services/women/', views.women),

    path('services/men/', views.men),

    path('team/', views.team),

    path('contacts/', views.contacts),

]