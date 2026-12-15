from rest_framework import serializers
from .models import ContactEnquiry


class ContactEnquiryCreateSerializer(serializers.ModelSerializer):
    website = serializers.CharField(required=False, allow_blank=True, write_only=True)

    class Meta:
        model = ContactEnquiry
        fields = ['full_name', 'email', 'phone', 'subject', 'message', 'website']

    def validate_website(self, value):
        if value and value.strip():
            raise serializers.ValidationError('Invalid submission.')
        return ''

    def validate_full_name(self, value):
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise serializers.ValidationError('Please enter your full name.')
        return cleaned

    def validate_subject(self, value):
        cleaned = value.strip()
        if len(cleaned) < 3:
            raise serializers.ValidationError('Please provide a brief subject.')
        return cleaned

    def validate_message(self, value):
        cleaned = value.strip()
        if len(cleaned) < 10:
            raise serializers.ValidationError('Please include a message of at least 10 characters.')
        return cleaned
