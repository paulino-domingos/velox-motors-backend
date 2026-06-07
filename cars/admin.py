from django.contrib import admin
from .models import Brand, Category, Car, CarImage, CarFeature

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'is_featured']
    list_filter = ['is_featured']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}

class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 0
    fields = ['image', 'alt_text', 'is_primary', 'order']

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['name', 'brand', 'year', 'price', 'fuel_type', 'is_available', 'is_featured']
    list_filter = ['brand', 'category', 'fuel_type', 'condition', 'is_available', 'is_featured']
    search_fields = ['name', 'description']
    list_editable = ['is_available', 'is_featured']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [CarImageInline]

@admin.register(CarImage)
class CarImageAdmin(admin.ModelAdmin):
    list_display = ['car', 'is_primary', 'order']

@admin.register(CarFeature)
class CarFeatureAdmin(admin.ModelAdmin):
    list_display = ['car', 'name', 'value']

