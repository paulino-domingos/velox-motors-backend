from django.contrib import admin
from . models import ContactRequest

@admin.register(ContactRequest)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'status', 'created_at']
    list_filter = ['status', 'subject']
    search_fields = ['name', 'email']
    
