from django.db import models
from apps.core.models import TimestampedModel


class ContactEnquiry(TimestampedModel):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('read', 'Read'),
        ('replied', 'Replied'),
        ('archived', 'Archived'),
    ]

    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True, default='')
    subject = models.CharField(max_length=180)
    message = models.TextField(max_length=4000)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', db_index=True)
    is_read = models.BooleanField(default=False, db_index=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Enquiry'
        verbose_name_plural = 'Contact Enquiries'

    def __str__(self):
        return f'{self.full_name} — {self.subject} ({self.get_status_display()})'
