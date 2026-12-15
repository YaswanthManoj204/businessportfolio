from rest_framework import serializers
from .models import (
    Statistic,
    Service,
    BusinessVenture,
    JourneyMilestone,
    Achievement,
    Project,
    Testimonial,
    MediaCoverage,
    Organisation,
)


class StatisticSerializer(serializers.ModelSerializer):
    class Meta:
        model = Statistic
        fields = ['id', 'label', 'value', 'prefix', 'suffix', 'display_order']


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = [
            'id',
            'number_label',
            'title',
            'short_summary',
            'description',
            'image',
            'image_alt',
            'enquiry_cta_text',
            'display_order',
        ]


class BusinessVentureSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusinessVenture
        fields = [
            'id',
            'name',
            'industry',
            'role',
            'founded_year',
            'description',
            'logo',
            'logo_alt',
            'cover_image',
            'cover_image_alt',
            'website_url',
            'display_order',
        ]


class JourneyMilestoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = JourneyMilestone
        fields = ['id', 'year', 'title', 'organisation', 'location', 'description', 'display_order']


class AchievementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Achievement
        fields = [
            'id',
            'title',
            'awarding_organisation',
            'year',
            'description',
            'image',
            'image_alt',
            'reference_url',
            'display_order',
        ]


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = [
            'id',
            'title',
            'category',
            'client_or_organisation',
            'year',
            'description',
            'cover_image',
            'cover_image_alt',
            'external_url',
            'display_order',
        ]


class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = [
            'id',
            'client_name',
            'designation',
            'company_name',
            'quote',
            'profile_image',
            'profile_image_alt',
            'display_order',
            'is_demo_data',
        ]


class MediaCoverageSerializer(serializers.ModelSerializer):
    class Meta:
        model = MediaCoverage
        fields = [
            'id',
            'publication_name',
            'title',
            'published_date',
            'summary',
            'cover_image',
            'cover_image_alt',
            'external_url',
            'display_order',
        ]


class OrganisationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organisation
        fields = ['id', 'name', 'relationship_role', 'logo', 'logo_alt', 'website_url', 'display_order']
