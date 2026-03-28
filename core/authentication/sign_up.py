from django.shortcuts import  redirect
from django.contrib.auth.models import User
from django.contrib import messages

"""signup main function"""
def signup_handle(request):
    #fetch all data on sign-up form 
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        #check inputs
        if not name.isalnum():
            messages.error(request, "Enter correct name ")
            redirect("/?tab=signup")
        #name string split to the list 
        fullname = name.split(" ")
        if len(fullname) < 2:
            messages.error(request, "Enter full name (First Last)")
            return redirect("/?tab=signup")
        elif '@' not in email:
            messages.error(request, "Enter valid Email")
            return redirect("/?tab=signup")
        elif len(password) < 6:
            messages.error(request, "Password must be 6 digits")
            return redirect("/?tab=signup")
        elif password != confirm_password:
            messages.error(request, "Invalid password please enter the correct password")
            return redirect("/?tab=signup")
        else:        
            #crate the user 
            myuser = User.objects.create_user(email.split('@')[0], email, password)
            myuser.first_name = fullname[0]
            myuser.last_name = fullname[-1]
            myuser.save()
            messages.success(request, "Your Power-Drive account has been successfully created.")
            return redirect("homepage")
    else:
        redirect("loginpage")
