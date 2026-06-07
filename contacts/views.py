from rest_framework import generics, permissions
from .serializers import ContactSerializer
from .models import ContactRequest

class ContactCreateView(generics.CreateAPIView):
    queryset = ContactRequest.objects.all()
    serializer_class = ContactSerializer
    permission_classes = [permissions.AllowAny]