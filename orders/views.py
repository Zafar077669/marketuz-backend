from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from decimal import Decimal

from cart.models import Cart
from .models import Order, OrderItem
from .serializers import OrderSerializer


class CheckoutAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user

        try:
            cart = Cart.objects.get(user=user)
        except Cart.DoesNotExist:
            return Response({"detail": "Savat topilmadi"}, status=400)

        if not cart.items.exists():
            return Response({"detail": "Savat bo‘sh"}, status=400)

        total_price = Decimal('0')

        # Order yaratamiz
        order = Order.objects.create(user=user, total_price=0)

        # Cart → OrderItem
        for item in cart.items.all():
            item_total = item.product.price * item.quantity
            total_price += item_total

            OrderItem.objects.create(
                order=order,
                product_title=item.product.title,
                price=item.product.price,
                quantity=item.quantity
            )

        order.total_price = total_price
        order.save()

        # Cart tozalaymiz
        cart.items.all().delete()

        serializer = OrderSerializer(order)
        return Response(serializer.data, status=201)
