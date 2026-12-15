from django.db import models
from .validators import validate_image_file, validate_favicon_file


class TimestampedModel(models.Model):
    """Abstract base model with created and updated timestamps."""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SingletonModel(TimestampedModel):
    """Abstract singleton model enforcing a single configuration row."""

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class SiteSettings(SingletonModel):
    site_name = models.CharField(max_length=120, default='Julian Mercer')
    tagline = models.CharField(
        max_length=220,
        default='Industrial Strategy, Capital Allocation & Operational Leadership',
    )
    logo = models.ImageField(
        upload_to='branding/',
        blank=True,
        null=True,
        validators=[validate_image_file],
        help_text='Optional custom wordmark/logo image (JPG, PNG, WEBP).',
    )
    logo_alt = models.CharField(max_length=160, blank=True, default='Site logo')
    favicon = models.ImageField(
        upload_to='branding/',
        blank=True,
        null=True,
        validators=[validate_favicon_file],
        help_text='Browser tab icon (PNG, ICO, WEBP, max 1 MB).',
    )
    footer_note = models.CharField(
        max_length=260,
        blank=True,
        default='Independent advisory & private industrial partnerships across Europe.',
    )
    copyright_holder = models.CharField(max_length=120, default='Julian Mercer')
    enable_live_contact_links = models.BooleanField(
        default=False,
        help_text='Enable clickable tel:, mailto:, and WhatsApp links in production once real contact details are set.',
    )
    is_demo_data = models.BooleanField(
        default=False,
        help_text='Indicates demonstration content that should be replaced before production launch.',
    )

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return self.site_name


class BrandingSettings(SingletonModel):
    primary_bg = models.CharField(max_length=20, default='#F6F3EE', help_text='Warm ivory primary background hex')
    secondary_bg = models.CharField(max_length=20, default='#ECE7DF', help_text='Soft stone secondary surface hex')
    dark_bg = models.CharField(max_length=20, default='#181715', help_text='Deep charcoal contrast background hex')
    ink_primary = models.CharField(max_length=20, default='#1A1917', help_text='Primary body & heading ink hex')
    ink_secondary = models.CharField(max_length=20, default='#5C5852', help_text='Muted editorial text hex')
    accent_color = models.CharField(max_length=20, default='#9A6E44', help_text='Muted burnished bronze accent hex')
    accent_hover = models.CharField(max_length=20, default='#7D5632', help_text='Deep bronze hover hex')
    display_font = models.CharField(max_length=100, default='Cormorant Garamond')
    body_font = models.CharField(max_length=100, default='Inter')

    class Meta:
        verbose_name = 'Branding & Design Tokens'
        verbose_name_plural = 'Branding & Design Tokens'

    def __str__(self):
        return 'Brand Palette & Typography'


class SectionVisibility(SingletonModel):
    show_about = models.BooleanField(default=True)
    show_stats = models.BooleanField(default=True)
    show_services = models.BooleanField(default=True)
    show_ventures = models.BooleanField(default=True)
    show_journey = models.BooleanField(default=True)
    show_achievements = models.BooleanField(default=True)
    show_projects = models.BooleanField(default=True)
    show_testimonials = models.BooleanField(default=True)
    show_media_coverage = models.BooleanField(default=True)
    show_organisations = models.BooleanField(default=True)
    show_contact = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Homepage Section Visibility'
        verbose_name_plural = 'Homepage Section Visibility'

    def __str__(self):
        return 'Homepage Section Visibility Controls'


class PersonalProfile(SingletonModel):
    full_name = models.CharField(max_length=120, default='Julian Mercer')
    designation = models.CharField(max_length=160, default='Managing Partner & Industrial Advisor')
    company_name = models.CharField(max_length=160, default='Mercer & Co. Industrial Partners')
    location = models.CharField(max_length=120, default='London & Zurich')

    # Hero
    hero_headline = models.CharField(
        max_length=220,
        default='Stewarding enduring industrial enterprises through complexity.',
    )
    hero_subheadline = models.TextField(
        default='Over two decades advising founders, boards, and private capital on operational turnarounds, cross-border acquisitions, and long-horizon value creation.',
    )
    hero_cta_primary_text = models.CharField(max_length=60, default='Arrange a Conversation')
    hero_cta_secondary_text = models.CharField(max_length=60, default='Explore Ventures')
    hero_portrait = models.ImageField(
        upload_to='profile/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    hero_portrait_alt = models.CharField(
        max_length=180,
        default='Portrait of Julian Mercer, Managing Partner',
    )

    # About
    about_heading = models.CharField(max_length=180, default='Discipline over noise. Substance over scale.')
    about_lead = models.TextField(
        default='True operational resilience is rarely built in boardroom presentations; it is forged on the factory floor, in disciplined capital allocation, and in patient governance.',
    )
    biography = models.TextField(
        default='Julian Mercer began his career in precision manufacturing engineering before leading operational restructurings across Northern Europe.',
    )
    personal_philosophy = models.TextField(
        blank=True,
        default='Every enduring business rests on three quiet pillars: unit-economic clarity, accountable leadership, and respect for craft.',
    )
    business_approach = models.TextField(
        blank=True,
        default='We partner selectively with mid-market industrial and infrastructure businesses where hands-on operational depth outperforms financial engineering.',
    )
    about_image = models.ImageField(
        upload_to='profile/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    about_image_alt = models.CharField(
        max_length=180,
        default='Julian Mercer advisory studio interior',
    )
    years_of_experience = models.PositiveIntegerField(default=22)

    # Contact
    contact_heading = models.CharField(max_length=180, default='Initiate a Private Discussion')
    contact_intro = models.TextField(
        default='For board advisory mandates, co-investment inquiries, or speaking invitations, please reach out directly or via the form below.',
    )
    email = models.EmailField(default='office@mercer-partners.example')
    phone = models.CharField(max_length=40, default='+44 20 7946 0192')
    whatsapp_number = models.CharField(
        max_length=40,
        blank=True,
        default='442079460192',
        help_text='International digits only without + or spaces for WhatsApp link.',
    )
    office_address = models.TextField(
        default='14 St James’s Square, London SW1Y 4LB, United Kingdom',
    )
    is_demo_data = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Personal Profile'
        verbose_name_plural = 'Personal Profile'

    def __str__(self):
        return f'{self.full_name} — {self.designation}'


class SocialLink(TimestampedModel):
    PLATFORM_CHOICES = [
        ('linkedin', 'LinkedIn'),
        ('x', 'X (Twitter)'),
        ('youtube', 'YouTube'),
        ('instagram', 'Instagram'),
        ('substack', 'Substack'),
        ('website', 'Website'),
    ]
    platform = models.CharField(max_length=30, choices=PLATFORM_CHOICES)
    label = models.CharField(max_length=60)
    url = models.URLField()
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    is_demo_data = models.BooleanField(default=False)

    class Meta:
        ordering = ['display_order', 'id']
        verbose_name = 'Social Media Link'
        verbose_name_plural = 'Social Media Links'

    def __str__(self):
        return f'{self.label} ({self.get_platform_display()})'
