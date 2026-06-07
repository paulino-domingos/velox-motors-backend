from rest_framework import serializers
from .models import Brand, Category, Car, CarImage, CarFeature


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ['id', 'name', 'slug', 'logo', 'description', 'is_featured']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'icon']

class CarImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarImage
        fields = ['id', 'image', 'alt_text', 'is_primary', 'order']

class CarListSerializer(serializers.ModelSerializer):
    brand = BrandSerializer(read_only = True)
    category = CategorySerializer(read_only=True)
    primary_image = serializers.SerializerMethodField()

    class Meta:
        model = Car
        fields = [
            'id', 'name', 'slug', 'brand', 'category',
            'year', 'price', 'mileage', 'fuel_type',
            'transmission', 'condition', 'is_available',
            'is_featured', 'primary_image'
        ]

    def get_primary_image(self, obj):
        # get main image
        image = obj.images.filter(is_primary=True).first()
        if image:
            return CarImageSerializer(image, context=self.context).data
        return None
    
class CarFeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarFeature
        fields = ['id', 'name', 'value']
    
class CarDetailSerializer(serializers.ModelSerializer):
    images = CarImageSerializer(many=True, read_only=True)
    features = CarFeatureSerializer(many=True, read_only=True)
    brand = BrandSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    

    class Meta:
        model = Car
        fields = [
            'id', 'name', 'slug', 'brand', 'category',
            'year', 'price', 'mileage', 'fuel_type',
            'transmission', 'condition', 'is_available', 'is_featured',
            'horsepower', 'engine_size', 'doors', 'seats',
            'color', 'description', 'images', 'features',
            'views_count', 'created_at'
]