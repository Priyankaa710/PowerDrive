from django.shortcuts import  redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages

"""login main function"""
def login_handle(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        # fetch username from authenticatio db set email as username during the sign-up 
        try:
            user_obj = User.objects.get(email=email)
            username = user_obj.username
        except User.DoesNotExist:
            messages.error(request, "User not found")
            return redirect("loginpage")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome {user.first_name}")
            return redirect("homepage")
        else:
            messages.error(request, "Invalid password")
            return redirect("loginpage")
        
    return redirect("loginpage")