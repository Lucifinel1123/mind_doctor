from django.contrib import admin

# Register your models here.
from .models import Doctor
# Register your models here.

class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email','is_active')
    list_display_links = ('id', 'name')
    list_editable = 'is_active',
    search_fields = ('id','name',  'email')
    list_per_page = 25

admin.site.register(Doctor, DoctorAdmin) 