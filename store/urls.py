from django.urls import path
from .views import *

urlpatterns = [
    path('api/products/', ProductListView.as_view(), name='product_list'),
    path('api/products/<slug:slug>/', ProductDetailView.as_view(), name='product_detail'),
    path('api/luxury-special/', LuxurySpecialListView.as_view(), name='luxury_special'),
    path('api/me/wishlist/', WishlistListView.as_view(), name='wishlist'),
]