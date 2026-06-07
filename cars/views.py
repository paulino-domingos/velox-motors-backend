from django.shortcuts import render
from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Brand, Category, Car
from .serializers import (
    BrandSerializer,
    CategorySerializer,
    CarListSerializer,
    CarDetailSerializer,
)

class BrandViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    lookup_field = 'slug'
    permission_classes = [permissions.AllowAny]

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'slug'
    permission_classes = [permissions.AllowAny]

class CarViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.AllowAny]
    lookup_field = 'slug'
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_fields = {
        'brand__slug': ['exact'],
        'category__slug': ['exact'],
        'fuel_type': ['exact'],
        'transmission': ['exact'],
        'condition': ['exact'],
        'is_featured': ['exact'],
        'year': ['exact', 'gte', 'lte'],
        'price': ['gte', 'lte'],
    }
    search_fields = ['name', 'description', 'brand__name']
    ordering_fields = ['price', 'year', 'mileage', 'created_at']
    ordering = ['-created_at']

    def get_queryset(self):
        return Car.objects.filter(is_available=True)

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CarDetailSerializer
        return CarListSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        # increment views — incrementar visualizações
        instance.views_count += 1
        instance.save(update_fields=['views_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def featured(self, request):
        # return featured cars — devolver carros em destaque
        cars = Car.objects.filter(
            is_available=True,
            is_featured=True
        )[:6]
        serializer = CarListSerializer(
            cars,
            many=True,
            context={'request': request}
        )
        return Response(serializer.data)
