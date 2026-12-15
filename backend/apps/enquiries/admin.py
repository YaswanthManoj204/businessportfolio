from django.contrib import admin
from .models import ContactEnquiry


@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'subject', 'status', 'is_read', 'created_at')
    list_filter = ('status', 'is_read', 'created_at')
    search_fields = ('full_name', 'email', 'subject', 'message')
    readonly_fields = ('full_name', 'email', 'phone', 'subject', 'message', 'ip_address', 'created_at', 'updated_at')
    list_editable = ('status', 'is_read')
    actions = ['mark_as_read', 'mark_as_unread', 'mark_as_replied']

    @admin.action(description='Mark selected enquiries as read')
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True, status='read')

    @admin.action(description='Mark selected enquiries as unread')
    def mark_as_unread(self, request, queryset):
        queryset.update(is_read=False, status='new')

    @admin.action(description='Mark selected enquiries as replied')
    def mark_as_replied(self, request, queryset):
        queryset.update(is_read=True, status='replied')
