from rest_framework import generics, permissions
from .serializers import TestimonialSerializer
from .models import Testimonial

class TestimonialView(generics.ListCreateAPIView):
    queryset = Testimonial.objects.filter(is_approved=True)
    serializer_class = TestimonialSerializer
    permission_classes = [permissions.AllowAny]
    