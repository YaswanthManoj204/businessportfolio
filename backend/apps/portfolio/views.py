from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from apps.core.models import (
    SiteSettings,
    BrandingSettings,
    SectionVisibility,
    PersonalProfile,
    SocialLink,
)
from apps.core.serializers import (
    SiteSettingsSerializer,
    BrandingSettingsSerializer,
    SectionVisibilitySerializer,
    PersonalProfileSerializer,
    SocialLinkSerializer,
)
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
from .serializers import (
    StatisticSerializer,
    ServiceSerializer,
    BusinessVentureSerializer,
    JourneyMilestoneSerializer,
    AchievementSerializer,
    ProjectSerializer,
    TestimonialSerializer,
    MediaCoverageSerializer,
    OrganisationSerializer,
)


@api_view(['GET'])
@permission_classes([AllowAny])
def homepage_view(request):
    """Consolidated endpoint delivering all active homepage content in a single request."""
    site_settings = SiteSettings.get_solo()
    branding = BrandingSettings.get_solo()
    visibility = SectionVisibility.get_solo()
    profile = PersonalProfile.get_solo()
    social_links = SocialLink.objects.filter(is_active=True)

    ctx = {'request': request}

    return Response({
        'site_settings': SiteSettingsSerializer(site_settings, context=ctx).data,
        'branding': BrandingSettingsSerializer(branding).data,
        'visibility': SectionVisibilitySerializer(visibility).data,
        'profile': PersonalProfileSerializer(profile, context=ctx).data,
        'social_links': SocialLinkSerializer(social_links, many=True).data,
        'statistics': StatisticSerializer(Statistic.objects.filter(is_active=True), many=True).data if visibility.show_stats else [],
        'services': ServiceSerializer(Service.objects.filter(is_active=True), many=True, context=ctx).data if visibility.show_services else [],
        'ventures': BusinessVentureSerializer(BusinessVenture.objects.filter(is_active=True), many=True, context=ctx).data if visibility.show_ventures else [],
        'journey': JourneyMilestoneSerializer(JourneyMilestone.objects.filter(is_active=True), many=True).data if visibility.show_journey else [],
        'achievements': AchievementSerializer(Achievement.objects.filter(is_active=True), many=True, context=ctx).data if visibility.show_achievements else [],
        'projects': ProjectSerializer(Project.objects.filter(is_active=True), many=True, context=ctx).data if visibility.show_projects else [],
        'testimonials': TestimonialSerializer(Testimonial.objects.filter(is_active=True), many=True, context=ctx).data if visibility.show_testimonials else [],
        'media_coverage': MediaCoverageSerializer(MediaCoverage.objects.filter(is_active=True), many=True, context=ctx).data if visibility.show_media_coverage else [],
        'organisations': OrganisationSerializer(Organisation.objects.filter(is_active=True), many=True, context=ctx).data if visibility.show_organisations else [],
    })


def _list_active(model_cls, serializer_cls, request):
    qs = model_cls.objects.filter(is_active=True)
    return Response(serializer_cls(qs, many=True, context={'request': request}).data)


@api_view(['GET'])
@permission_classes([AllowAny])
def services_list_view(request):
    return _list_active(Service, ServiceSerializer, request)


@api_view(['GET'])
@permission_classes([AllowAny])
def ventures_list_view(request):
    return _list_active(BusinessVenture, BusinessVentureSerializer, request)


@api_view(['GET'])
@permission_classes([AllowAny])
def journey_list_view(request):
    return _list_active(JourneyMilestone, JourneyMilestoneSerializer, request)


@api_view(['GET'])
@permission_classes([AllowAny])
def achievements_list_view(request):
    return _list_active(Achievement, AchievementSerializer, request)


@api_view(['GET'])
@permission_classes([AllowAny])
def projects_list_view(request):
    return _list_active(Project, ProjectSerializer, request)


@api_view(['GET'])
@permission_classes([AllowAny])
def testimonials_list_view(request):
    return _list_active(Testimonial, TestimonialSerializer, request)


@api_view(['GET'])
@permission_classes([AllowAny])
def media_coverage_list_view(request):
    return _list_active(MediaCoverage, MediaCoverageSerializer, request)


@api_view(['GET'])
@permission_classes([AllowAny])
def organisations_list_view(request):
    return _list_active(Organisation, OrganisationSerializer, request)
