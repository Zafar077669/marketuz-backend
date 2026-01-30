from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import Cart, CartItem
from .serializers import CartSerializer, AddToCartSerializer
from products.models import Product


def get_user_cart(user):
    cart, _ = Cart.objects.get_or_create(user=user)
    return cart


class CartAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        cart = get_user_cart(request.user)
        serializer = CartSerializer(cart)
        return Response(serializer.data)


class AddToCartAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = AddToCartSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        product = Product.objects.get(id=serializer.validated_data['product_id'])
        qty = serializer.validated_data['quantity']

        cart = get_user_cart(request.user)
        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product
        )

        if created:
            item.quantity = qty
        else:
            item.quantity += qty

        item.save()

        return Response(
            {"message": "Mahsulot savatga qo‘shildi"},
            status=status.HTTP_201_CREATED
        )


class UpdateCartItemAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, item_id):
        cart = get_user_cart(request.user)
        item = CartItem.objects.get(id=item_id, cart=cart)

        quantity = request.data.get('quantity')
        if quantity is None or int(quantity) < 1:
            return Response(
                {"error": "quantity >= 1 bo‘lishi kerak"},
                status=status.HTTP_400_BAD_REQUEST
            )

        item.quantity = int(quantity)
        item.save()

        return Response({"message": "Quantity yangilandi"})


class RemoveCartItemAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, item_id):
        cart = get_user_cart(request.user)
        item = CartItem.objects.get(id=item_id, cart=cart)
        item.delete()

        return Response({"message": "Mahsulot savatdan o‘chirildi"})
