
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from decimal import Decimal

from .models import Cart, CartItems
from products.models import Products


# Display Cart
class CartViews(LoginRequiredMixin, View):

    def get(self, request):

        userobj = request.user

        cartobj = Cart.objects.filter(user=userobj).first()

        if cartobj is None:
            return render(request, 'cart/cart.html', {
                'cartitems': [],
                'cartno': None,
                'totalamount': Decimal('0.00'),
                'totalquantity': 0
            })

        cartitems_qs = CartItems.objects.filter(
            cart=cartobj
        ).select_related('product')

        cartitems = []
        totalamount = Decimal('0.00')
        totalquantity = 0

        for item in cartitems_qs:

            amount = item.product.price * item.quantity

            item_details = {
                'cartno': item.cartitemno,
                'cart': item.cart,
                'product': item.product,
                'quantity': item.quantity,
                'amount': amount
            }

            cartitems.append(item_details)

            totalamount += amount
            totalquantity += item.quantity

        return render(request, 'cart/cart.html', {
            'cartitems': cartitems,
            'cartno': cartobj.cartno,
            'totalamount': totalamount,
            'totalquantity': totalquantity
        })


    # Add Product To Cart
    def post(self, request, pk):

        qty = int(request.POST.get('qty', 1))

        if qty <= 0:
            return redirect('homeurl')

        userobj = request.user

        productobj = get_object_or_404(
            Products,
            prdno=pk
        )

        cartobj, created = Cart.objects.get_or_create(
            user=userobj
        )

        cartitemobj, created = CartItems.objects.get_or_create(
            cart=cartobj,
            product=productobj,
            defaults={'quantity': qty}
        )

        if not created:
            cartitemobj.quantity += qty
            cartitemobj.save()

        return redirect('getcartitemsurl')


# Delete Cart Item
class ModifyCart(LoginRequiredMixin, View):

    def get(self, request, pk):

        cartitemobj = get_object_or_404(
            CartItems,
            cartitemno=pk,
            cart__user=request.user
        )

        cartitemobj.delete()

        return redirect('getcartitemsurl')
