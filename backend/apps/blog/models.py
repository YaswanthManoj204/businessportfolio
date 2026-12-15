import uuid
from django.db import models
from django.db.models import Q
from django.utils import timezone
from django.utils.text import slugify
from django_ckeditor_5.fields import CKEditor5Field
from apps.core.models import TimestampedModel
from apps.core.validators import validate_image_file
from .utils import sanitize_html, calculate_reading_time


class Author(TimestampedModel):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=140, blank=True, default='')
    bio = models.TextField(blank=True, default='')
    avatar = models.ImageField(
        upload_to='blog/authors/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    avatar_alt = models.CharField(max_length=160, blank=True, default='')
    is_demo_data = models.BooleanField(default=False)

    class Meta:
        ordering = ['name']
        verbose_name = 'Blog Author'
        verbose_name_plural = 'Blog Authors'

    def __str__(self):
        return self.name


class Category(TimestampedModel):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(blank=True, default='')
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'name']
        verbose_name = 'Blog Category'
        verbose_name_plural = 'Blog Categories'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Tag(TimestampedModel):
    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(max_length=80, unique=True, blank=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Blog Tag'
        verbose_name_plural = 'Blog Tags'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class BlogPostQuerySet(models.QuerySet):
    def publicly_visible(self):
        now = timezone.now()
        return self.filter(
            Q(status='published') | Q(status='scheduled'),
            published_at__lte=now,
        )


class BlogPost(TimestampedModel):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('scheduled', 'Scheduled'),
    ]
    TWITTER_CARD_CHOICES = [
        ('summary_large_image', 'Summary with Large Image'),
        ('summary', 'Summary'),
    ]

    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True, blank=True, db_index=True)
    excerpt = models.TextField(
        max_length=420,
        help_text='Concise summary shown on the blog listing page and as SEO fallback.',
    )
    content = CKEditor5Field('Article Content', config_name='editorial')

    featured_image = models.ImageField(
        upload_to='blog/featured/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    featured_image_alt = models.CharField(
        max_length=200,
        blank=True,
        default='',
        help_text='Descriptive ALT text for accessibility and image SEO.',
    )

    author = models.ForeignKey(Author, on_delete=models.PROTECT, related_name='posts')
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='posts',
    )
    tags = models.ManyToManyField(Tag, blank=True, related_name='posts')

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft', db_index=True)
    is_featured = models.BooleanField(default=False, db_index=True)
    published_at = models.DateTimeField(null=True, blank=True, db_index=True)
    reading_time_minutes = models.PositiveIntegerField(default=1, editable=False)
    preview_token = models.UUIDField(default=uuid.uuid4, editable=False)

    # Article-specific SEO
    seo_title = models.CharField(max_length=160, blank=True, default='')
    seo_description = models.CharField(max_length=320, blank=True, default='')
    canonical_url = models.URLField(blank=True, default='')
    og_title = models.CharField(max_length=160, blank=True, default='')
    og_description = models.CharField(max_length=320, blank=True, default='')
    og_image = models.ImageField(
        upload_to='blog/og/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    twitter_card_type = models.CharField(
        max_length=30,
        choices=TWITTER_CARD_CHOICES,
        default='summary_large_image',
    )
    no_index = models.BooleanField(default=False, help_text='Prevent search engines from indexing this article.')
    no_follow = models.BooleanField(default=False, help_text='Tell search engines not to follow links on this article.')

    is_demo_data = models.BooleanField(default=False)

    objects = BlogPostQuerySet.as_manager()

    class Meta:
        ordering = ['-published_at', '-created_at']
        indexes = [
            models.Index(fields=['status', 'published_at']),
            models.Index(fields=['slug']),
        ]
        verbose_name = 'Blog Article'
        verbose_name_plural = 'Blog Articles'

    def _generate_unique_slug(self):
        base_slug = slugify(self.title)[:210] or 'article'
        slug = base_slug
        counter = 2
        qs = BlogPost.objects.exclude(pk=self.pk)
        while qs.filter(slug=slug).exists() or SlugRedirect.objects.filter(old_slug=slug).exclude(post=self).exists():
            slug = f'{base_slug}-{counter}'
            counter += 1
        return slug

    def save(self, *args, **kwargs):
        old_slug = None
        if self.pk:
            try:
                old_slug = BlogPost.objects.values_list('slug', flat=True).get(pk=self.pk)
            except BlogPost.DoesNotExist:
                old_slug = None

        if not self.slug:
            self.slug = self._generate_unique_slug()

        if self.status == 'published' and not self.published_at:
            self.published_at = timezone.now()

        # Sanitize rich text & compute reading time
        self.content = sanitize_html(self.content)
        self.reading_time_minutes = calculate_reading_time(self.content)

        super().save(*args, **kwargs)

        if old_slug and old_slug != self.slug:
            SlugRedirect.objects.update_or_create(old_slug=old_slug, defaults={'post': self})

    @property
    def is_publicly_visible(self):
        if self.status in ('published', 'scheduled') and self.published_at:
            return self.published_at <= timezone.now()
        return False

    def __str__(self):
        return f'{self.title} [{self.get_status_display()}]'


class SlugRedirect(models.Model):
    old_slug = models.SlugField(max_length=240, unique=True, db_index=True)
    post = models.ForeignKey(BlogPost, on_delete=models.CASCADE, related_name='slug_redirects')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Blog Slug Redirect'
        verbose_name_plural = 'Blog Slug Redirects'

    def __str__(self):
        return f'{self.old_slug} -> {self.post.slug}'
