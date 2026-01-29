from django.db import models
from django.conf import settings
from doctors.models import Doctor
from contacts.models import Contact
from django.core.validators import MinValueValidator, MaxValueValidator 

# Create your models here.
class Comment(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='comment')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='comment')
    contact = models.ForeignKey(Contact, on_delete=models.CASCADE, related_name='comment')
    content = models.TextField(max_length=1000)
    create_time = models.DateTimeField(auto_now_add=True)

    parent = models.ForeignKey(
        'self', 
        on_delete=models.CASCADE,
        related_name="children",
        null=True, 
        blank=True,
    )

    rating = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1, message="Rating must be at least 1 star"), 
            MaxValueValidator(5, message="Rating cannot exceed 5 stars")  
        ],
        help_text="Please select a rating from 1 to 5 stars" 
        )
    
    class Meta:
        ordering = ["-create_time"]

    def __str__(self):
        return self.name
    
    