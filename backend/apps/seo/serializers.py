from rest_framework import serializers
from .models import GlobalSEO, HomepageSEO, BlogListingSEO


class GlobalSEOSerializer(serializers.ModelSerializer):
    class Meta:
        model = GlobalSEO
        fields = [
            'site_title',
            'default_meta_description',
            'base_url',
            'default_og_title',
            'default_og_description',
            'default_og_image',
            'language_code',
            'allow_indexing',
            'ga_measurement_id',
        ]


class HomepageSEOSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomepageSEO
        fields = [
            'seo_title',
            'meta_description',
            'canonical_url',
            'og_title',
            'og_description',
            'og_image',
            'twitter_card_type',
            'no_index',
            'no_follow',
            'enable_structured_data',
        ]


class BlogListingSEOSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogListingSEO
        fields = [
            'seo_title',
            'meta_description',
            'canonical_url',
            'og_title',
            'og_description',
            'og_image',
            'no_index',
            'no_follow',
        ]
