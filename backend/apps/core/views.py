from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import SiteSettings, PersonalProfile, BrandingSettings, SectionVisibility, SocialLink
from .serializers import (
    SiteSettingsSerializer,
    PersonalProfileSerializer,
    BrandingSettingsSerializer,
    SectionVisibilitySerializer,
    SocialLinkSerializer,
)


@api_view(['GET'])
@permission_classes([AllowAny])
def site_settings_view(request):
    settings_obj = SiteSettings.get_solo()
    branding_obj = BrandingSettings.get_solo()
    visibility_obj = SectionVisibility.get_solo()
    social_links = SocialLink.objects.filter(is_active=True)
    return Response({
        'site': SiteSettingsSerializer(settings_obj, context={'request': request}).data,
        'branding': BrandingSettingsSerializer(branding_obj).data,
        'visibility': SectionVisibilitySerializer(visibility_obj).data,
        'social_links': SocialLinkSerializer(social_links, many=True).data,
    })


@api_view(['GET'])
@permission_classes([AllowAny])
def profile_view(request):
    profile = PersonalProfile.get_solo()
    return Response(PersonalProfileSerializer(profile, context={'request': request}).data)
