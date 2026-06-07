from rest_framework import serializers
from .models import ContactRequest

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactRequest
        fields = ['id', 'car', 'name', 'email', 'phone', 
                  'subject', 'message', 'status', 'created_at']
        read_only_fields = ['id', 'status', 'created_at']
        