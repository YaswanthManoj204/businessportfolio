from rest_framework import serializers
from .models import (
    SiteSettings,
    BrandingSettings,
    SectionVisibility,
    PersonalProfile,
    SocialLink,
)


class SiteSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteSettings
        fields = [
            'site_name',
            'tagline',
            'logo',
            'logo_alt',
            'favicon',
            'footer_note',
            'copyright_holder',
            'enable_live_contact_links',
        ]


class BrandingSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = BrandingSettings
        fields = [
            'primary_bg',
            'secondary_bg',
            'dark_bg',
            'ink_primary',
            'ink_secondary',
            'accent_color',
            'accent_hover',
            'display_font',
            'body_font',
        ]


class SectionVisibilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = SectionVisibility
        fields = [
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
        ]


class PersonalProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = PersonalProfile
        fields = [
            'full_name',
            'designation',
            'company_name',
            'location',
            'hero_headline',
            'hero_subheadline',
            'hero_cta_primary_text',
            'hero_cta_secondary_text',
            'hero_portrait',
            'hero_portrait_alt',
            'about_heading',
            'about_lead',
            'biography',
            'personal_philosophy',
            'business_approach',
            'about_image',
            'about_image_alt',
            'years_of_experience',
            'contact_heading',
            'contact_intro',
            'email',
            'phone',
            'whatsapp_number',
            'office_address',
        ]


class SocialLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialLink
        fields = ['id', 'platform', 'label', 'url', 'display_order']
