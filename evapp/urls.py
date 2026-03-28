from django.contrib import admin
from django.urls import path
from . import views

#importing login and sign-up files
from core.authentication import login
from core.authentication import sign_up
#import current location file
from core.backend import current_location
#import destionation file
from core.backend import destionation

#importing functionality files
from core.backend import charging_finder
from core.backend import showroom
from core.backend import washing_centers
from core.backend import stores
from django.contrib.auth import views as auth_views

#path('login/', auth_views.LoginView.as_view(), name='login'),
urlpatterns = [
    # pages
    path("", views.LoginPageView.as_view(), name="loginpage"),
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path("homepage/", views.HomepageView.as_view(), name="homepage"),
    path("aboutpage/", views.AboutPageView.as_view(), name="aboutpage"),
    path("chargepage/", views.ChargePageView.as_view(), name="chargepage"),
    path("storepage/", views.StorePageView.as_view(), name="storepage"),
    path("showroompage/", views.ShowroomPageView.as_view(), name="showroompage"),
    path("washpage/", views.WashPageView.as_view(), name="washpage"),

    # api
    path("api/receive-location/", current_location.receive_location, name="receive_location"),
    path("api/receive-destination/",destionation.getdestination,name='destination'),
    
    path("api/route/", charging_finder.route_api, name="route_api"),
    path("api/nearest-showroom/", showroom.nearest_showroom, name="nearest_showroom"),
    path("api/nearest-washing-centers/", washing_centers.nearest_washing_centers, name="nearest_showroom_washing_centers"),
    path("api/nearest-ev-stores/", stores.nearest_ev_stores, name="nearest_ev_stores"),
    #signup
    path("signup",sign_up.signup_handle,name='signup'),
    #login
    path("login", login.login_handle, name='login')
]
