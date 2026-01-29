from django.shortcuts import render, redirect
from django.contrib import messages,auth
from django.contrib.auth.models import User
from contacts.models import Contact
from doctors.models import Doctor
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import PasswordResetView
from django.urls import reverse_lazy


# Create your views here.
def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request, user)
            messages.success(request, 'You are now logged in')
            try :
                doctor = Doctor.objects.get(user=user)
                return redirect('accounts:DR_dashboard')
            except Doctor.DoesNotExist:
                return redirect('accounts:dashboard')
        else:
            messages.error(request, 'Invalid credentials')
            return redirect('accounts:login')
    else:
        return render(request, 'accounts/login.html')

def logout(request):
    if request.method=='POST':
        auth.logout(request)
        return redirect('pages:index')

def register(request):
    if request.method == 'POST':
        # Handle registration logic here
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']
        dr_name = request.POST.get('dr_name','')
        account_type = request.POST.get('account_type', 'user')
        #phone = request.POST.get('phone') 

        if password == password2:
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists')
                return redirect("accounts:register")
            else:
                if User.objects.filter(email=email).exists():
                    messages.error(request, 'Email already exists')
                    return redirect("accounts:register")
                else:
                    user = User.objects.create_user(
                        username=username, 
                        password=password, 
                        email=email)
                    user.save()
                    if account_type == 'doctor':
                        doctor = Doctor.objects.create(
                            name=dr_name,
                            email=email,
                            user=user,
                        )
                        doctor.save()
                        messages.success(request, 'You are now registered as doctor')
                    else:
                        messages.success(request, 'You are now registered and can log in')
                    
                    return redirect("accounts:login")
        else:
            messages.error(request, 'Passwords do not match')
            return redirect("accounts:register")
    else:    
        url_account_type = request.GET.get('account_type', 'user')
        account_type_map = {
            'individual': 'user',
            'doctor': 'doctor',
            'user': 'user',
        }
        account_type = account_type_map.get(url_account_type, 'user')
        
        context = {
            'account_type': account_type
        }
        return render(request, 'accounts/register.html',context)

def dashboard(request):
    try :
        doctor = Doctor.objects.get(user=request.user)
        return redirect('accounts:DR_dashboard')
    except Doctor.DoesNotExist:
        user_contacts = Contact.objects.all().filter(
            user_id=request.user.id).order_by('-contact_date')
        context = {"contacts": user_contacts}
        return render(request, 'accounts/dashboard.html', context)

def DR_dashboard(request):
    doctor = Doctor.objects.get(user=request.user)
    user_contacts = Contact.objects.all().filter(
    doctor=doctor).order_by('-contact_date')
    context = {"contacts": user_contacts}
    return render(request, 'accounts/DR_dashboard.html', context)

@login_required
def DR_info(request):
    # Check if user is associated with a company
    try:
        doctor = Doctor.objects.get(user=request.user)
    except Doctor.DoesNotExist:
        # User is not a company HR, silently redirect to individual dashboard
        return redirect('accounts:dashboard')
    
    if request.method=='POST':
        #user_id = request.POST['user_id']
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        cost = request.POST.get('cost', '')
        qualification = request.POST.get('qualification', '')
        description = request.POST['description']
        
        # Update company info
        doctor.name = name
        doctor.email = email
        doctor.phone = phone
        doctor.cost = cost
        doctor.qualification = qualification
        doctor.description = description
        doctor.description = description

        # Handle logo file upload
        if 'photo' in request.FILES:
            doctor.photo = request.FILES['photo']
        if 'qua_prove' in request.FILES:
            doctor.qua_prove = request.FILES['prove']
        doctor.save()
        
        messages.success(request, 'Your information updated successfully')
        return redirect('accounts:DR_dashboard')  
    else:
        return render(request, 'accounts/DR_info.html')

def custom_password_reset(request):
    """Custom password reset view with debug logging"""
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        print(f"DEBUG: Password reset requested for email: '{email}'")

        # Check if user exists
        users = User.objects.filter(email__iexact=email)
        print(f"DEBUG: Found {users.count()} user(s) with email '{email}'")

        for user in users:
            print(f"DEBUG: User found - username: {user.username}, email: {user.email}, is_active: {user.is_active}")
            # Check if user is associated with a company
            try:
                doctor = Doctor.objects.get(user=user)
                print(f"DEBUG: User is a doctor: {doctor.name}")
            except Doctor.DoesNotExist:
                print("DEBUG: User is an individual user")

    # Use Django's built-in PasswordResetView
    return PasswordResetView.as_view(
        template_name="accounts/password_reset.html",
        success_url=reverse_lazy('accounts:password_reset_done'),
        email_template_name="registration/password_reset_email.html"
    )(request)