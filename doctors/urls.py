from django.urls import path
from . import views

app_name = 'doctors'

urlpatterns = [
    path('doctors/', views.doctors, name='doctors'),
    path('<int:doctor_id>/', views.doctor, name='doctor'),
    path('search/', views.search, name='search'),
]