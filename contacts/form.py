from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['appointment','message']
        widgets = {
            'message' : forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your message here',
                'rows': 5
            })
        }
        widgets = {
            'appointment': forms.DateTimeInput(attrs={
                'type': 'datetime-local'}),
        }
        
    