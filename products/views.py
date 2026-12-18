from django.shortcuts import render
from django.http import HttpResponse
from .models import Products
from django.contrib.auth.decorators import login_required
from rest_framework.decorators import api_view
from. serializer import prdserializer
from rest_framework.response import Response

# Create your views here.
def listProducts(request):
    return render(request,'list_products.html')
@login_required(login_url='loginurl')
def getproducts(request):
    if request.method=='GET':
        
       prd_qs= Products.objects.all()
       return render (request,'products/home.html',{'products':prd_qs})
def datailproduct(request,pk):
    if request.method=='GET':
       prd= Products.objects.get(prdno=pk)
       return render(request, 'products/detail.html', {'product': prd})
   
@api_view(['GET'])
def products(request):
    if request.method=='GET':
        producty_qs=Products.object.all()
        s_obj=prdserializer(producty_qs,many=True)
        return Response(s_obj.data)        
