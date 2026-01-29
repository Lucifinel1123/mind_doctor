from django.db import models
from django.conf import settings

# Create your models here
class Doctor(models.Model):
    name= models.CharField(max_length=200)
    photo=models.ImageField(upload_to='photo/%Y/%m/%d/')
    description = models.TextField(blank=True)
    qualification = models.CharField(max_length=200)
    qua_prove = models.ImageField(upload_to='prove/%Y/%m/%d/')
    qua_prove_pdf = models.FileField('qualification (PDF only)', upload_to='cv/%Y/%m/%d/',default=None)
    cost = models.CharField(max_length=200)
    phone = models.CharField(max_length=20, blank='00000000')
    email = models.EmailField(max_length=50,unique=True,blank=False)
    is_active = models.BooleanField(default=False)
    available = models.BooleanField(default=True)
    list_date = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='doctor')
    

    def __str__(self):
        return self.name