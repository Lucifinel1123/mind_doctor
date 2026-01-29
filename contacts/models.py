from django.db import models
from django.conf import settings
from doctors.models import Doctor


# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    message = models.TextField(blank=True)
    appointment = models.DateTimeField()
    state = models.BooleanField(default=False)
    accept_appointment = models.BooleanField(default=False)
    contact_date = models.DateTimeField(auto_now_add=True)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='contact')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='contact')
    
    def __str__(self):
        return self.name