from django.db import models
from cars.models import Car
from phonenumber_field.modelfields import PhoneNumberField

class ContactRequest(models.Model):
    SUBJECT_CHOICES = [
        ('info', 'Informação'),
        ('test_drive', 'Test Drive'),
        ('proposal', 'Proposta'),
        ('other', 'Outro'),
    ]
    STATUS_CHOICES = [
            ('new', 'Novo'),
            ('read', 'Lido'),
            ('replied', 'Respondido'),
            ('closed', 'Fechado'),
        ]
    # Car relation
    car = models.ForeignKey(
        Car,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='contacts'
    )

    # client info
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = PhoneNumberField(blank=True)
    subject = models.CharField(
        max_length=20,
        choices = SUBJECT_CHOICES,
        default= 'info'
    )
    message = models.TextField()

    # status 
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Contact Requests' 
    
    def __str__(self):
        return (f'{self.name} - {self.subject} ({self.status})')

