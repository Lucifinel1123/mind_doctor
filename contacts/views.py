from django.shortcuts import render,redirect, get_object_or_404
from .models import Contact
from doctors.models import Doctor
from django.contrib import messages
from .form import ContactForm
# Create your views here.

def contact(request):
    if request.method=='POST':
        
        doctor_id = request.POST['doctor_id']
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        message = request.POST['message']
        user_id = request.POST['user_id']
        appointment = request.POST['appointment']
        doctor = get_object_or_404(Doctor, id=doctor_id)
        if request.user.is_authenticated:
            has_contacted = Contact.objects.all().filter(doctor_id = doctor_id, user_id = user_id)
            if has_contacted:
                messages.error(request, 'You have already made an inquiry for this listing')
                return redirect('doctors:doctor', doctor_id = doctor_id)
        contact = Contact(doctor=doctor, doctor_id=doctor_id, name=name, appointment=appointment,
                            email=email, phone=phone, message=message, user=request.user)
        contact.save()

        messages.success(request, 'Your request has been submitted, doctor representative will get back to you soon.')
        return redirect('doctors:doctor', doctor_id=doctor_id)

def delete_contact(request, contact_id):
    contact = get_object_or_404(Contact,pk=contact_id)
    contact.delete()
    return redirect( 'accounts:dashboard')

def edit_contact(request, contact_id):
    contact = get_object_or_404(Contact,pk=contact_id)
    if request.method == "POST":
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            return redirect("accounts:dashboard")
    else:
        form = ContactForm(instance=contact)
            
    return render(request, "contacts/edit_contact.html", {"form": form, "contact": contact})