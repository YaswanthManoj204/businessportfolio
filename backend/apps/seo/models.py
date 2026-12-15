from django.core.validators import RegexValidator
from django.db import models
from apps.core.models import SingletonModel
from apps.core.validators import validate_image_file

ga_validator = RegexValidator(
    regex=r'^$|^G-[A-Z0-9]{6,16}$',
    message='Enter a valid Google Analytics 4 Measurement ID (e.g. G-XXXXXXXXXX) or leave blank.',
)

token_validator = RegexValidator(
    regex=r'^[A-Za-z0-9_\-]*$',
    message='Verification token may only contain letters, numbers, hyphens, and underscores.',
)


class GlobalSEO(SingletonModel):
    site_title = models.CharField(
        max_length=140,
        default='Julian Mercer — Managing Partner & Industrial Advisor',
    )
    default_meta_description = models.CharField(
        max_length=320,
        default='Personal portfolio and editorial journal of Julian Mercer, Managing Partner at Mercer & Co. Industrial Partners.',
    )
    base_url = models.URLField(
        default='http://localhost:8000',
        help_text='Canonical base URL without trailing slash (e.g. https://julianmercer.com).',
    )
    default_og_title = models.CharField(max_length=160, blank=True, default='')
    default_og_description = models.CharField(max_length=320, blank=True, default='')
    default_og_image = models.ImageField(
        upload_to='seo/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    language_code = models.CharField(max_length=16, default='en')
    allow_indexing = models.BooleanField(
        default=True,
        help_text='Disable to instruct search engines not to index the entire website.',
    )
    google_verification_token = models.CharField(
        max_length=120,
        blank=True,
        default='',
        validators=[token_validator],
    )
    bing_verification_token = models.CharField(
        max_length=120,
        blank=True,
        default='',
        validators=[token_validator],
    )
    ga_measurement_id = models.CharField(
        max_length=30,
        blank=True,
        default='',
        validators=[ga_validator],
        help_text='Optional GA4 Measurement ID (e.g. G-XXXXXXXXXX).',
    )

    class Meta:
        verbose_name = 'Global SEO Settings'
        verbose_name_plural = 'Global SEO Settings'

    def __str__(self):
        return 'Global SEO Configuration'


class HomepageSEO(SingletonModel):
    TWITTER_CARD_CHOICES = [
        ('summary_large_image', 'Summary with Large Image'),
        ('summary', 'Summary'),
    ]
    seo_title = models.CharField(
        max_length=160,
        default='Julian Mercer — Managing Partner & Industrial Advisor',
    )
    meta_description = models.CharField(
        max_length=320,
        default='Over two decades advising founders, boards, and private capital on industrial turnarounds, cross-border acquisitions, and long-horizon value creation.',
    )
    canonical_url = models.URLField(blank=True, default='')
    og_title = models.CharField(max_length=160, blank=True, default='')
    og_description = models.CharField(max_length=320, blank=True, default='')
    og_image = models.ImageField(
        upload_to='seo/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    twitter_card_type = models.CharField(max_length=30, choices=TWITTER_CARD_CHOICES, default='summary_large_image')
    no_index = models.BooleanField(default=False)
    no_follow = models.BooleanField(default=False)
    enable_structured_data = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Homepage SEO'
        verbose_name_plural = 'Homepage SEO'

    def __str__(self):
        return 'Homepage SEO Settings'


class BlogListingSEO(SingletonModel):
    seo_title = models.CharField(
        max_length=160,
        default='Journal & Perspectives — Julian Mercer',
    )
    meta_description = models.CharField(
        max_length=320,
        default='Essays and field notes on industrial strategy, capital allocation, governance, and European manufacturing.',
    )
    canonical_url = models.URLField(blank=True, default='')
    og_title = models.CharField(max_length=160, blank=True, default='')
    og_description = models.CharField(max_length=320, blank=True, default='')
    og_image = models.ImageField(
        upload_to='seo/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    no_index = models.BooleanField(default=False)
    no_follow = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Blog Listing SEO'
        verbose_name_plural = 'Blog Listing SEO'

    def __str__(self):
        return 'Blog Listing SEO Settings'
