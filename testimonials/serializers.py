from rest_framework import serializers
from . models import Testimonial

class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = ['id', 'name', 'car_bought', 'avatar',
                  'rating', 'message', 'created_at' ]
        read_only_fields = ['id', 'created_at']