from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.db.models import F, Avg, Prefetch
from django.shortcuts import get_object_or_404
from .models import *
from .serializers import *
from rest_framework.permissions import IsAuthenticated




class ProductListView(APIView):
    def get(self, request):
        products = Product.objects.select_related('brand', 'category').all()
        serializer = ProductListSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ProductDetailView(APIView):
    def get(self, request, slug):
        product = get_object_or_404(
            Product.objects.select_related('brand', 'category')
            .prefetch_related('images', 'colors', 'comments'),
            slug=slug
        )

        Product.objects.filter(pk=product.pk).update(click_count=F('click_count') + 1)

        product.click_count += 1

        serializer = ProductDetailSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)



class LuxurySpecialListView(APIView):
    def get(self, request):
        products = Product.objects.filter(
            is_special=True,
            is_luxury=True,
            is_available=True
        )

        avg_price = products.aggregate(average_price=Avg('price'))['average_price']

        serializer = LuxurySpecialSerializer(products, many=True)

        data = {
            'products': serializer.data,
            'average_luxury_price': avg_price or 0
        }
        return Response(data, status=status.HTTP_200_OK)


class WishlistListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        wishlists = Wishlist.objects.filter(user=request.user).select_related(
            'product', 'user'
        ).prefetch_related(
            'product__images'
        )
        serializer = WishlistSerializer(wishlists, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
