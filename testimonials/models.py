from django.db import models

class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    car_bought = models.CharField(max_length=100, blank=True)
    avatar = models.ImageField(upload_to='testimonials/', blank=True)
    rating = models.PositiveIntegerField(default=5)
    message = models.TextField()
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Testimonials'

    def __str__(self):
        return f'{self.name} - {self.rating}'

