from django.db import models
from apps.core.models import TimestampedModel
from apps.core.validators import validate_image_file


class OrderedPublishableModel(TimestampedModel):
    display_order = models.PositiveIntegerField(default=0, db_index=True)
    is_active = models.BooleanField(default=True, db_index=True)
    is_demo_data = models.BooleanField(
        default=False,
        help_text='Marks this record as demonstration content.',
    )

    class Meta:
        abstract = True
        ordering = ['display_order', 'id']


class Statistic(OrderedPublishableModel):
    label = models.CharField(max_length=100)
    value = models.PositiveIntegerField()
    prefix = models.CharField(max_length=10, blank=True, default='')
    suffix = models.CharField(max_length=15, blank=True, default='')

    class Meta(OrderedPublishableModel.Meta):
        verbose_name = 'Professional Statistic'
        verbose_name_plural = 'Professional Statistics'

    def __str__(self):
        return f'{self.prefix}{self.value}{self.suffix} — {self.label}'


class Service(OrderedPublishableModel):
    number_label = models.CharField(max_length=10, default='01')
    title = models.CharField(max_length=160)
    short_summary = models.CharField(max_length=240)
    description = models.TextField()
    image = models.ImageField(
        upload_to='services/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    image_alt = models.CharField(max_length=180, blank=True, default='')
    enquiry_cta_text = models.CharField(max_length=80, default='Discuss This Mandate')

    class Meta(OrderedPublishableModel.Meta):
        verbose_name = 'Service & Expertise'
        verbose_name_plural = 'Services & Expertise'

    def __str__(self):
        return f'{self.number_label} — {self.title}'


class BusinessVenture(OrderedPublishableModel):
    name = models.CharField(max_length=160)
    industry = models.CharField(max_length=120)
    role = models.CharField(max_length=140)
    founded_year = models.CharField(max_length=20, blank=True, default='')
    description = models.TextField()
    logo = models.ImageField(
        upload_to='ventures/logos/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    logo_alt = models.CharField(max_length=160, blank=True, default='')
    cover_image = models.ImageField(
        upload_to='ventures/covers/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    cover_image_alt = models.CharField(max_length=180, blank=True, default='')
    website_url = models.URLField(blank=True, default='')

    class Meta(OrderedPublishableModel.Meta):
        verbose_name = 'Business Venture'
        verbose_name_plural = 'Business Ventures'

    def __str__(self):
        return f'{self.name} ({self.role})'


class JourneyMilestone(OrderedPublishableModel):
    year = models.CharField(max_length=30)
    title = models.CharField(max_length=160)
    organisation = models.CharField(max_length=160)
    location = models.CharField(max_length=100, blank=True, default='')
    description = models.TextField()

    class Meta(OrderedPublishableModel.Meta):
        verbose_name = 'Professional Journey Milestone'
        verbose_name_plural = 'Professional Journey'

    def __str__(self):
        return f'{self.year} — {self.title} at {self.organisation}'


class Achievement(OrderedPublishableModel):
    title = models.CharField(max_length=180)
    awarding_organisation = models.CharField(max_length=160)
    year = models.CharField(max_length=20)
    description = models.TextField(blank=True, default='')
    image = models.ImageField(
        upload_to='achievements/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    image_alt = models.CharField(max_length=180, blank=True, default='')
    reference_url = models.URLField(blank=True, default='')

    class Meta(OrderedPublishableModel.Meta):
        verbose_name = 'Achievement & Award'
        verbose_name_plural = 'Achievements & Awards'

    def __str__(self):
        return f'{self.title} ({self.year})'


class Project(OrderedPublishableModel):
    title = models.CharField(max_length=180)
    category = models.CharField(max_length=100)
    client_or_organisation = models.CharField(max_length=160)
    year = models.CharField(max_length=20)
    description = models.TextField()
    cover_image = models.ImageField(
        upload_to='projects/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    cover_image_alt = models.CharField(max_length=180, blank=True, default='')
    external_url = models.URLField(blank=True, default='')

    class Meta(OrderedPublishableModel.Meta):
        verbose_name = 'Notable Project'
        verbose_name_plural = 'Notable Projects'

    def __str__(self):
        return f'{self.title} — {self.client_or_organisation}'


class Testimonial(OrderedPublishableModel):
    client_name = models.CharField(max_length=120)
    designation = models.CharField(max_length=140)
    company_name = models.CharField(max_length=140)
    quote = models.TextField()
    profile_image = models.ImageField(
        upload_to='testimonials/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    profile_image_alt = models.CharField(max_length=160, blank=True, default='')

    class Meta(OrderedPublishableModel.Meta):
        verbose_name = 'Client Testimonial'
        verbose_name_plural = 'Client Testimonials'

    def __str__(self):
        return f'{self.client_name}, {self.company_name}'


class MediaCoverage(OrderedPublishableModel):
    publication_name = models.CharField(max_length=120)
    title = models.CharField(max_length=220)
    published_date = models.DateField()
    summary = models.TextField(blank=True, default='')
    cover_image = models.ImageField(
        upload_to='media_coverage/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    cover_image_alt = models.CharField(max_length=180, blank=True, default='')
    external_url = models.URLField(blank=True, default='')

    class Meta(OrderedPublishableModel.Meta):
        verbose_name = 'Media Coverage & Interview'
        verbose_name_plural = 'Media Coverage & Interviews'

    def __str__(self):
        return f'{self.publication_name}: {self.title}'


class Organisation(OrderedPublishableModel):
    name = models.CharField(max_length=160)
    relationship_role = models.CharField(max_length=140)
    logo = models.ImageField(
        upload_to='organisations/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    logo_alt = models.CharField(max_length=160, blank=True, default='')
    website_url = models.URLField(blank=True, default='')

    class Meta(OrderedPublishableModel.Meta):
        verbose_name = 'Associated Organisation'
        verbose_name_plural = 'Associated Organisations'

    def __str__(self):
        return f'{self.name} — {self.relationship_role}'
