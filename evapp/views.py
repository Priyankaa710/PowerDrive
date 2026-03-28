from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from django.urls import reverse_lazy
from django.contrib import messages 

#from django import http
class HomepageView(LoginRequiredMixin, TemplateView):
    template_name = 'home.html'
    #login url is static that is why i used reverse_lazy 
    login_url = reverse_lazy('login')
    #user do not login then shows this msg
    def handle_no_permission(self):
        messages.error(self.request, "Please login to continue.")
        return super().handle_no_permission() 
        #return http.HttpResponseForbidden("You are not allowed.")
        
class LoginPageView(TemplateView):
    template_name = 'login.html'   
    
class AboutPageView(LoginRequiredMixin, TemplateView):
    template_name = 'about.html' 
    #login_url = reverse_lazy('login')
    redirect_field_name = 'chargepage'
    #raise_exception = True  
    #permission_denied_message = "You must login first."
    
class ChargePageView(TemplateView):
    template_name = 'charge.html'  
    '''
    login_url = 'login'
    def handle_no_permission(self):
        messages.error(self.request, 'Please login to continue')
        return super().handle_no_permission()
    '''
    
class StorePageView(LoginRequiredMixin, TemplateView):
    template_name = 'store.html'
    login_url = 'login'
    def handle_no_permission(self):
        messages.error(self.request, 'Please login to continue')
        return super().handle_no_permission()
       
class ShowroomPageView(LoginRequiredMixin, TemplateView):
    template_name = 'showroom.html'
    login_url = 'login'
    def handle_no_permission(self):
        messages.error(self.request, 'Please login to continue')
        return super().handle_no_permission() 
      
class WashPageView(LoginRequiredMixin, TemplateView):
    template_name = 'wash.html' 
    login_url = 'login'
    def handle_no_permission(self):
        messages.error(self.request, 'Please login to continue')
        return super().handle_no_permission()  

# pages
'''
def homepage(request): return render(request, "home.html")
def loginpage(request): return render(request, "login.html")
def aboutpage(request): return render(request, "about.html")
def chargepage(request): return render(request, "charge.html")
def storepage(request): return render(request, "store.html")
def showroompage(request): return render(request, "showroom.html")
def washpage(request): return render(request, "wash.html")
'''
    
                                
