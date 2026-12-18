from django.urls import path
from . import views


urlpatterns = [
    path('add-cart/<int:pk>/',views.CartViews.as_view(),name='addtocarturl'),
    path('getcartitems/',views.CartViews.as_view(),name='getcartitemsurl'),
    path('deletecartitem/<int:pk>/',views.ModifyCart.as_view(),name='deletecartitemurl')
]
