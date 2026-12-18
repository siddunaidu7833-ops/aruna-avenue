
from django.shortcuts import render, redirect
from django.views import View
from cart.models import Cart, CartItems
from .models import Orders, OrderItems
from django.db.models import Sum
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST


class OrdersView(View):

    def get(self, request, pk):
        return redirect('getcartitemsurl')

    def post(self, request, pk):

        cartobj = Cart.objects.get(cartno=pk)

        cartitems_qs = CartItems.objects.filter(cart=cartobj)

        orderobject = Orders.objects.create(user=request.user)

        for item in cartitems_qs:

            OrderItems.objects.create(
                orders=orderobject,
                product=item.product,
                quantity=item.quantity,
                amount=item.product.price * item.quantity
            )

            item.delete()

        cartobj.delete()

        return redirect('generatebillurl', pk=orderobject.orderno)


def generatebill(request, pk):

    orderobj = Orders.objects.get(orderno=pk)

    orderitems_qs = OrderItems.objects.filter(orders=orderobj)

    total = orderitems_qs.aggregate(
        Sum('amount')
    )['amount__sum'] or 0

    return render(
        request,
        'orders/bill.html',
        {
            'orderitems': orderitems_qs,
            'total': total
        }
    )

@login_required
def myorders(request):

    orderitems = OrderItems.objects.filter(
        orders__user=request.user
    ).select_related(
        'orders', 'product'
    ).order_by('orders__orderno')

    return render(
        request,
        'orders/myorders.html',
        {'orderitems': orderitems}
    )
    
    
@login_required
@require_POST
def deleteorder(request, pk):

    orderobj = get_object_or_404(
        Orders,
        orderno=pk,
        user=request.user
    )

    orderobj.delete()

    return redirect('myordersurl')