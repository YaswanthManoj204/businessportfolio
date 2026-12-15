from rest_framework import status
from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from .serializers import ContactEnquiryCreateSerializer


class ContactRateThrottle(ScopedRateThrottle):
    scope = 'contact_enquiry'


@api_view(['POST'])
@permission_classes([AllowAny])
@throttle_classes([ContactRateThrottle])
def contact_submit_view(request):
    serializer = ContactEnquiryCreateSerializer(data=request.data)
    if serializer.is_valid():
        data = dict(serializer.validated_data)
        data.pop('website', None)
        ip = request.META.get('HTTP_X_FORWARDED_FOR', '').split(',')[0].strip() or request.META.get('REMOTE_ADDR')
        from .models import ContactEnquiry
        ContactEnquiry.objects.create(ip_address=ip or None, **data)
        return Response(
            {'detail': 'Thank you. Your enquiry has been received and will be reviewed shortly.'},
            status=status.HTTP_201_CREATED,
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
