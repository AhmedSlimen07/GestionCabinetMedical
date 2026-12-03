from django.shortcuts import render
from django.http import HttpResponse
from .models import Doctor
# Create your views here.
#CRUD

#function based view
#/home
def home(request):
    return HttpResponse("<h1>Bonjour 3A13 dans notre application de gestion de cabinet medical !!!</h1>")

#/doctors
def getDoctorList(request):
    #doctorlist
    listName = "Doctor List"
    doctorlist = Doctor.objects.all()
    return render(request, 'Account/doctor_list.html', {'listName': listName, 'doctorList': doctorlist})

#/doctors/:id


#/patients