from django.urls import path
from .import views
urlpatterns=[
     path('register/',views.AccontVies.as_view(),name='registerurl'),
     path('login/',views.LoginView.as_view(),name='loginurl'),
     path('logout/',views.LogoutView.as_view(),name='logouturl'),
 ]