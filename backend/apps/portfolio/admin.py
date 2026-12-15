from django.contrib import admin
from django.utils.html import format_html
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


class BasePortfolioAdmin(admin.ModelAdmin):
    list_editable = ('display_order', 'is_active')
    list_filter = ('is_active', 'is_demo_data')
    ordering = ('display_order', 'id')

    @admin.display(description='Preview')
    def image_preview(self, obj):
        img = getattr(obj, 'cover_image', None) or getattr(obj, 'image', None) or getattr(obj, 'profile_image', None) or getattr(obj, 'logo', None)
        if img:
            return format_html('<img src="{}" style="height:40px;width:auto;object-fit:cover;border-radius:2px;" />', img.url)
        return '—'


@admin.register(Statistic)
class StatisticAdmin(BasePortfolioAdmin):
    list_display = ('label', 'prefix', 'value', 'suffix', 'display_order', 'is_active', 'is_demo_data')
    search_fields = ('label',)


@admin.register(Service)
class ServiceAdmin(BasePortfolioAdmin):
    list_display = ('number_label', 'title', 'image_preview', 'display_order', 'is_active', 'is_demo_data')
    search_fields = ('title', 'short_summary', 'description')


@admin.register(BusinessVenture)
class BusinessVentureAdmin(BasePortfolioAdmin):
    list_display = ('name', 'industry', 'role', 'founded_year', 'image_preview', 'display_order', 'is_active', 'is_demo_data')
    search_fields = ('name', 'industry', 'role', 'description')


@admin.register(JourneyMilestone)
class JourneyMilestoneAdmin(BasePortfolioAdmin):
    list_display = ('year', 'title', 'organisation', 'location', 'display_order', 'is_active', 'is_demo_data')
    search_fields = ('year', 'title', 'organisation', 'description')


@admin.register(Achievement)
class AchievementAdmin(BasePortfolioAdmin):
    list_display = ('title', 'awarding_organisation', 'year', 'image_preview', 'display_order', 'is_active', 'is_demo_data')
    search_fields = ('title', 'awarding_organisation', 'description')


@admin.register(Project)
class ProjectAdmin(BasePortfolioAdmin):
    list_display = ('title', 'category', 'client_or_organisation', 'year', 'image_preview', 'display_order', 'is_active', 'is_demo_data')
    search_fields = ('title', 'category', 'client_or_organisation', 'description')


@admin.register(Testimonial)
class TestimonialAdmin(BasePortfolioAdmin):
    list_display = ('client_name', 'designation', 'company_name', 'image_preview', 'display_order', 'is_active', 'is_demo_data')
    search_fields = ('client_name', 'company_name', 'quote')


@admin.register(MediaCoverage)
class MediaCoverageAdmin(BasePortfolioAdmin):
    list_display = ('publication_name', 'title', 'published_date', 'image_preview', 'display_order', 'is_active', 'is_demo_data')
    search_fields = ('publication_name', 'title', 'summary')


@admin.register(Organisation)
class OrganisationAdmin(BasePortfolioAdmin):
    list_display = ('name', 'relationship_role', 'image_preview', 'display_order', 'is_active', 'is_demo_data')
    search_fields = ('name', 'relationship_role')
