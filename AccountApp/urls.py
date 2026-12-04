from django.urls import path
from . import views
urlpatterns = [
    #path
    path('home/', views.home, name='accountapp_home'),
    path('doctors/', views.doctor_list, name='accountapp_doctor_list'),
]