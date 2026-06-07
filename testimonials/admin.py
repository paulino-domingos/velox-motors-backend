from django.contrib import admin
from . models import Testimonial

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'rating', 'car_bought', 'is_approved', 'created_at']
    list_filter = ['is_approved', 'rating']
    search_fields = ['name']
    list_editable = ['is_approved']