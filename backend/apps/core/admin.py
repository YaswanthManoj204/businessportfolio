from django.contrib import admin
from django.utils.html import format_html
from .models import (
    SiteSettings,
    BrandingSettings,
    SectionVisibility,
    PersonalProfile,
    SocialLink,
)


class SingletonAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not self.model.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(SiteSettings)
class SiteSettingsAdmin(SingletonAdmin):
    list_display = ('site_name', 'enable_live_contact_links', 'is_demo_data', 'updated_at')


@admin.register(BrandingSettings)
class BrandingSettingsAdmin(SingletonAdmin):
    list_display = ('primary_bg', 'dark_bg', 'accent_color', 'display_font', 'body_font')


@admin.register(SectionVisibility)
class SectionVisibilityAdmin(SingletonAdmin):
    list_display = (
        'show_about',
        'show_stats',
        'show_services',
        'show_ventures',
        'show_journey',
        'show_achievements',
        'show_projects',
        'show_testimonials',
        'show_media_coverage',
        'show_organisations',
        'show_contact',
    )


@admin.register(PersonalProfile)
class PersonalProfileAdmin(SingletonAdmin):
    readonly_fields = ('hero_portrait_preview', 'about_image_preview', 'updated_at')
    fieldsets = (
        ('Identity', {
            'fields': ('full_name', 'designation', 'company_name', 'location', 'years_of_experience', 'is_demo_data'),
        }),
        ('Hero Section', {
            'fields': (
                'hero_headline',
                'hero_subheadline',
                'hero_cta_primary_text',
                'hero_cta_secondary_text',
                'hero_portrait',
                'hero_portrait_preview',
                'hero_portrait_alt',
            ),
        }),
        ('About Section', {
            'fields': (
                'about_heading',
                'about_lead',
                'biography',
                'personal_philosophy',
                'business_approach',
                'about_image',
                'about_image_preview',
                'about_image_alt',
            ),
        }),
        ('Direct Contact Details', {
            'fields': ('contact_heading', 'contact_intro', 'email', 'phone', 'whatsapp_number', 'office_address'),
        }),
    )

    @admin.display(description='Hero Portrait Preview')
    def hero_portrait_preview(self, obj):
        if obj.hero_portrait:
            return format_html('<img src="{}" style="height:90px;width:auto;object-fit:cover;border-radius:2px;" />', obj.hero_portrait.url)
        return '—'

    @admin.display(description='About Image Preview')
    def about_image_preview(self, obj):
        if obj.about_image:
            return format_html('<img src="{}" style="height:90px;width:auto;object-fit:cover;border-radius:2px;" />', obj.about_image.url)
        return '—'


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('label', 'platform', 'url', 'display_order', 'is_active', 'is_demo_data')
    list_editable = ('display_order', 'is_active')
    list_filter = ('platform', 'is_active', 'is_demo_data')


# Customize Admin Site Branding & Dashboard Context
admin.site.site_header = 'Julian Mercer — Executive Portfolio & Editorial CMS'
admin.site.site_title = 'Portfolio & Blog CMS'
admin.site.index_title = 'Content & Editorial Overview'

_original_index = admin.site.index


def _custom_admin_index(request, extra_context=None):
    from django.utils import timezone
    from apps.blog.models import BlogPost
    from apps.enquiries.models import ContactEnquiry

    now = timezone.now()
    extra_context = extra_context or {}
    extra_context['dashboard_metrics'] = {
        'total_blogs': BlogPost.objects.count(),
        'published_blogs': BlogPost.objects.filter(status='published', published_at__lte=now).count(),
        'draft_blogs': BlogPost.objects.filter(status='draft').count(),
        'scheduled_blogs': BlogPost.objects.filter(status='scheduled', published_at__gt=now).count(),
        'total_enquiries': ContactEnquiry.objects.count(),
        'unread_enquiries': ContactEnquiry.objects.filter(is_read=False).count(),
        'recent_blogs': BlogPost.objects.order_by('-updated_at')[:5],
    }
    return _original_index(request, extra_context=extra_context)


admin.site.index = _custom_admin_index
