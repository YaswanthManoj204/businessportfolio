from django.db.models import Count, Q
from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import BlogPost, Category, SlugRedirect
from .serializers import (
    BlogPostListSerializer,
    BlogPostDetailSerializer,
    CategorySerializer,
)


class BlogPagination(PageNumberPagination):
    page_size = 9
    page_size_query_param = 'page_size'
    max_page_size = 30


@api_view(['GET'])
@permission_classes([AllowAny])
def blog_list_view(request):
    qs = (
        BlogPost.objects.publicly_visible()
        .select_related('author', 'category')
        .prefetch_related('tags')
    )

    category_slug = request.query_params.get('category', '').strip()
    if category_slug:
        qs = qs.filter(category__slug=category_slug)

    search = request.query_params.get('search', '').strip()
    if search:
        qs = qs.filter(
            Q(title__icontains=search)
            | Q(excerpt__icontains=search)
            | Q(content__icontains=search)
            | Q(category__name__icontains=search)
            | Q(tags__name__icontains=search)
        ).distinct()

    featured_param = request.query_params.get('featured', '').lower()
    if featured_param == 'true':
        qs = qs.filter(is_featured=True)

    paginator = BlogPagination()
    page = paginator.paginate_queryset(qs, request)
    serializer = BlogPostListSerializer(page, many=True, context={'request': request})
    return paginator.get_paginated_response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def blog_detail_view(request, slug):
    preview_token = request.query_params.get('preview', '').strip()
    qs = BlogPost.objects.select_related('author', 'category').prefetch_related('tags')

    post = qs.filter(slug=slug).first()
    if not post:
        redirect_entry = SlugRedirect.objects.select_related('post').filter(old_slug=slug).first()
        if redirect_entry and redirect_entry.post.is_publicly_visible:
            return Response(
                {'redirect_to_slug': redirect_entry.post.slug},
                status=status.HTTP_200_OK,
            )
        return Response({'detail': 'Article not found.'}, status=status.HTTP_404_NOT_FOUND)

    is_preview = bool(preview_token and str(post.preview_token) == preview_token)
    if not post.is_publicly_visible and not is_preview:
        return Response({'detail': 'Article not found.'}, status=status.HTTP_404_NOT_FOUND)

    related_qs = (
        BlogPost.objects.publicly_visible()
        .select_related('author', 'category')
        .prefetch_related('tags')
        .exclude(pk=post.pk)
    )
    if post.category:
        related_qs = related_qs.filter(category=post.category)
    related_posts = list(related_qs[:3])
    if len(related_posts) < 3:
        extra = (
            BlogPost.objects.publicly_visible()
            .select_related('author', 'category')
            .prefetch_related('tags')
            .exclude(pk__in=[post.pk] + [p.pk for p in related_posts])[: 3 - len(related_posts)]
        )
        related_posts.extend(extra)

    return Response({
        'post': BlogPostDetailSerializer(post, context={'request': request}).data,
        'related': BlogPostListSerializer(related_posts, many=True, context={'request': request}).data,
        'is_preview': is_preview,
    })


@api_view(['GET'])
@permission_classes([AllowAny])
def blog_categories_view(request):
    now = timezone.now()
    categories = Category.objects.annotate(
        post_count=Count(
            'posts',
            filter=Q(posts__status__in=['published', 'scheduled'], posts__published_at__lte=now),
        )
    ).order_by('display_order', 'name')
    return Response(CategorySerializer(categories, many=True).data)
