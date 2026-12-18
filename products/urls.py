from django.urls import path
from . import views

urlpatterns = [
    path('list/',views.listProducts),
    path('home/',views.getproducts,name='homeurl'),
    path('detail/<int:pk>/',views.datailproduct,name='detailurl'),
    path('products/',views.products,),
]
