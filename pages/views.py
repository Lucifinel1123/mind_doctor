from django.shortcuts import render
from doctors.models import Doctor
#from doctors.models import Doctor+

def index(request):
    doctors = Doctor.objects.order_by('-list_date').filter(is_active=True, available=True)[:3]
    context = {
        'doctors': doctors,
    }
    return render(request,'pages/index.html', context)

def about(request):
    return render(request,'pages/about.html')