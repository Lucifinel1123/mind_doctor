from django.shortcuts import render, get_object_or_404
from .models import Doctor
from django.core.paginator import Paginator
from django.db.models import Q
# Create your views here.

def doctors(request):
    doctor = Doctor.objects.filter(is_active=True)
    paginator = Paginator(doctor,3)
    page = request.GET.get('page')
    paged_doctors = paginator.get_page(page)
    context = {"doctors" : paged_doctors}
    return render(request, 'doctors/doctors.html', context)

def doctor(request,doctor_id):
    doctor = get_object_or_404(Doctor, pk=doctor_id)
    context = {"doctor" : doctor}
    return render(request, 'doctors/doctor.html', context)

def search(request):
    queryset_list = Doctor.objects.order_by('-list_date')
    if 'keywords' in request.GET:
        keywords = request.GET['keywords']
        if keywords:
            queryset_list = queryset_list.filter(Q(description__icontains=keywords)| Q(title__icontains=keywords) | Q(doctor__name__icontains=keywords))
    if 'cost' in request.GET:
        cost = request.GET['cost']
        if cost:
            queryset_list =queryset_list.filter(cost__iexact=cost) 
            
    paginator = Paginator(queryset_list,3)
    page = request.GET.get('page')
    paged_doctors = paginator.get_page(page)                   
    context = {
        "doctors" : paged_doctors,
        'values': request.GET
    }
    return render(request, 'doctors/search.html', context)