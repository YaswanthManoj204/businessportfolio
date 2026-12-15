from django.contrib import admin
from django.utils import timezone
from django.utils.html import format_html
from .models import Author, Category, Tag, BlogPost, SlugRedirect


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'avatar_preview', 'is_demo_data')
    search_fields = ('name', 'role')

    @admin.display(description='Avatar')
    def avatar_preview(self, obj):
        if obj.avatar:
            return format_html('<img src="{}" style="height:36px;width:36px;object-fit:cover;border-radius:50%;" />', obj.avatar.url)
        return '—'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'display_order')
    list_editable = ('display_order',)
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'author',
        'status',
        'is_featured',
        'published_at',
        'reading_time_minutes',
        'image_preview',
        'is_demo_data',
    )
    list_filter = ('status', 'is_featured', 'category', 'is_demo_data', 'published_at')
    search_fields = ('title', 'excerpt', 'content', 'slug')
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ('tags',)
    readonly_fields = ('reading_time_minutes', 'preview_link', 'serp_preview', 'created_at', 'updated_at')
    date_hierarchy = 'published_at'
    actions = ['make_published', 'make_draft']

    fieldsets = (
        ('Article Content', {
            'fields': ('title', 'slug', 'excerpt', 'content', 'author', 'category', 'tags'),
        }),
        ('Media', {
            'fields': ('featured_image', 'featured_image_alt'),
        }),
        ('Publication & Scheduling', {
            'fields': ('status', 'is_featured', 'published_at', 'reading_time_minutes', 'preview_link', 'is_demo_data'),
        }),
        ('SEO & Social Sharing', {
            'classes': ('collapse',),
            'fields': (
                'serp_preview',
                'seo_title',
                'seo_description',
                'canonical_url',
                'og_title',
                'og_description',
                'og_image',
                'twitter_card_type',
                'no_index',
                'no_follow',
            ),
        }),
        ('Timestamps', {
            'classes': ('collapse',),
            'fields': ('created_at', 'updated_at'),
        }),
    )

    @admin.display(description='Featured Image')
    def image_preview(self, obj):
        if obj.featured_image:
            return format_html('<img src="{}" style="height:40px;width:64px;object-fit:cover;border-radius:2px;" />', obj.featured_image.url)
        return '—'

    @admin.display(description='Draft Preview Link')
    def preview_link(self, obj):
        if not obj.pk:
            return 'Save article first to generate a secure preview link.'
        url = f'/blogs/{obj.slug}?preview={obj.preview_token}'
        return format_html('<a href="{}" target="_blank" rel="noopener">Open Secure Preview ↗</a>', url)

    @admin.display(description='Search Engine Result Preview')
    def serp_preview(self, obj):
        title = obj.seo_title or obj.title or 'Article Title'
        desc = obj.seo_description or obj.excerpt or 'Meta description preview will appear here.'
        slug = obj.slug or 'article-slug'
        return format_html(
            '<div style="max-width:600px;padding:12px 16px;border:1px solid #d4d0c8;background:#fff;font-family:Arial,sans-serif;">'
            '<div style="font-size:12px;color:#4d5156;">https://yourdomain.com/blogs/{}</div>'
            '<div style="font-size:18px;color:#1a0dab;margin:4px 0;">{}</div>'
            '<div style="font-size:13px;color:#4d5156;line-height:1.4;">{}</div>'
            '</div>',
            slug,
            title[:65],
            desc[:160],
        )

    @admin.action(description='Publish selected articles')
    def make_published(self, request, queryset):
        now = timezone.now()
        for post in queryset:
            post.status = 'published'
            if not post.published_at:
                post.published_at = now
            post.save()

    @admin.action(description='Revert selected articles to Draft')
    def make_draft(self, request, queryset):
        queryset.update(status='draft')


@admin.register(SlugRedirect)
class SlugRedirectAdmin(admin.ModelAdmin):
    list_display = ('old_slug', 'post', 'created_at')
    search_fields = ('old_slug', 'post__title')
