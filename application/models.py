from django.db import models
from django.utils import timezone


class JobApplication(models.Model):
    STATUS_CHOICES = [
        ('applied', 'Applied'),
        ('interview', 'Interview'),
        ('offer', 'Offer'),
        ('rejected', 'Rejected'),
    ]

    company = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='applied')
    applied_date = models.DateField(default=timezone.localdate)

    class Meta:
        ordering = ['-applied_date']

    def __str__(self):
        return f'{self.role} at {self.company}'
