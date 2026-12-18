from django.urls import path
from . import views

urlpatterns = [
    path('createorder/<int:pk>/', views.OrdersView.as_view(), name='chreateorderurl'),
    path('generatebill/<int:pk>/', views.generatebill, name='generatebillurl'),
    path('myorders/', views.myorders, name='myordersurl'),
    path('deleteorder/<int:pk>/', views.deleteorder,name='deleteorderurl'),
]