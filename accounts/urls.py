from django.urls import path
from . import views

#urlpatterns is a list of URL routes. Django uses it to map incoming URLs to specific view functions.
urlpatterns = [
    path('register/',views.register,name='register'),
    path('login/',views.user_login,name='login'),
    path('logout/',views.user_logout, name='logout'),
    path('provider/profile/',views.update_provider_profile,name='provider_profile'),
]