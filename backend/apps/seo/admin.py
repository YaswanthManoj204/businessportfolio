from django.contrib import admin
from .models import GlobalSEO, HomepageSEO, BlogListingSEO


class SingletonSEOAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not self.model.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(GlobalSEO)
class GlobalSEOAdmin(SingletonSEOAdmin):
    fieldsets = (
        ('Site Identity', {
            'fields': ('site_title', 'default_meta_description', 'base_url', 'language_code'),
        }),
        ('Default Open Graph', {
            'fields': ('default_og_title', 'default_og_description', 'default_og_image'),
        }),
        ('Indexing & Verification', {
            'fields': ('allow_indexing', 'google_verification_token', 'bing_verification_token', 'ga_measurement_id'),
        }),
    )


@admin.register(HomepageSEO)
class HomepageSEOAdmin(SingletonSEOAdmin):
    pass


@admin.register(BlogListingSEO)
class BlogListingSEOAdmin(SingletonSEOAdmin):
    pass
