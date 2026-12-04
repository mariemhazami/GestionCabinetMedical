from django.shortcuts import render
from django.http import HttpResponse
from .models import Doctor

# Create your views here.
#crud
#function base template
def home(request):
    return HttpResponse("<h1>bonjour 3A17</h1>")
def doctor_list(request):
    doctor_list = Doctor.objects.all()
    return render(request, 'Account/doctor_list.html', {'doctors': doctor_list})

#class based template
