from django.db import models
from django.utils.text import slugify


class Brand(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    logo = models.ImageField(upload_to='brands/', blank=True)
    description = models.TextField(blank=True)  
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Brands'
    
    def save(self, *args, **kwargs): 
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
    
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Categories'
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name
    
class Car (models.Model):

    FUEL_CHOICES = [
        ('gasoline', 'Gasolina'),
        ('diesel', 'Diesel'),
        ('electric', 'Elétrico'),
        ('hybrid', 'Híbrido'),
        ('plugin_hybrid', 'Híbrido Plug-in'),
        ('lpg', 'GPL'),
    ]

    TRANSMISSION_CHOICES = [
        ('manual', 'Manual'),
        ('automatic', 'Automático'),
        ('semi_automatic', 'Semi-automático'),
    ]

    CONDITION_CHOICES = [
        ('new', 'Novo'),
        ('used', 'Usado'),
        ('certified', 'Certificado'),
    ]

    brand = models.ForeignKey(
        Brand,
        on_delete=models.CASCADE,
        related_name='cars'
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name='cars',
    ) 

    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    year = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    mileage = models.PositiveIntegerField(default=0)


    fuel_type = models.CharField(
        max_length=20,
        choices=FUEL_CHOICES
        )
    transmission = models.CharField(
        max_length=20,
        choices = TRANSMISSION_CHOICES
    )
    horsepower = models.PositiveIntegerField(blank=True, null=True)
    engine_size = models.CharField(max_length=10, blank=True)
    doors = models.PositiveIntegerField(default=4)
    seats = models.PositiveIntegerField(default=5)
    color = models.CharField(max_length=50, blank=True)
    condition = models.CharField(
        max_length=20,
        choices = CONDITION_CHOICES,
        default='used'
    )

    description = models.TextField(blank=True)
    is_available = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    views_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f'{self.brand.name} {self.name} {self.year}')
        super().save(*args, **kwargs)

    def __str__(self):
        return (f'{self.brand.name} {self.name} {self.year}')

class CarImage(models.Model):
    car = models.ForeignKey(
        Car,
        on_delete = models.CASCADE,
        related_name='images',
    )
    image = models.ImageField(upload_to='cars/')
    alt_text = models.CharField(max_length=200, blank=True)
    is_primary = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f'{self.car.name} - image {self.order}'
    
class CarFeature(models.Model):
    car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name='features'
    )
    
    name = models.CharField(max_length=100)
    value = models.CharField(max_length=200)

    def __str__(self):
        return f'{self.name}: {self.value}'