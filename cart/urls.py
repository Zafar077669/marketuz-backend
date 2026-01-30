from django.urls import path
from .views import (
    CartAPIView,
    AddToCartAPIView,
    UpdateCartItemAPIView,
    RemoveCartItemAPIView,
)

urlpatterns = [
    path('cart/', CartAPIView.as_view()),
    path('cart/add/', AddToCartAPIView.as_view()),
    path('cart/item/<int:item_id>/', UpdateCartItemAPIView.as_view()),
    path('cart/item/<int:item_id>/delete/', RemoveCartItemAPIView.as_view()),
]
