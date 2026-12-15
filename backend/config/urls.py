from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve
from apps.core.views import site_settings_view, profile_view
from apps.portfolio.views import (
    homepage_view,
    services_list_view,
    ventures_list_view,
    journey_list_view,
    achievements_list_view,
    projects_list_view,
    testimonials_list_view,
    media_coverage_list_view,
    organisations_list_view,
)
from apps.blog.views import blog_list_view, blog_detail_view, blog_categories_view
from apps.enquiries.views import contact_submit_view
from apps.seo.views import seo_settings_view, sitemap_xml_view, robots_txt_view, ssr_frontend_view

urlpatterns = [
    # Django Admin & CKEditor 5 upload
    path('admin/', admin.site.urls),
    path('ckeditor5/', include('django_ckeditor_5.urls')),

    # Technical SEO endpoints
    path('sitemap.xml', sitemap_xml_view, name='sitemap-xml'),
    path('robots.txt', robots_txt_view, name='robots-txt'),

    # REST API endpoints
    path('api/site-settings/', site_settings_view, name='api-site-settings'),
    path('api/profile/', profile_view, name='api-profile'),
    path('api/homepage/', homepage_view, name='api-homepage'),
    path('api/services/', services_list_view, name='api-services'),
    path('api/business-ventures/', ventures_list_view, name='api-ventures'),
    path('api/professional-journey/', journey_list_view, name='api-journey'),
    path('api/achievements/', achievements_list_view, name='api-achievements'),
    path('api/projects/', projects_list_view, name='api-projects'),
    path('api/testimonials/', testimonials_list_view, name='api-testimonials'),
    path('api/media-coverage/', media_coverage_list_view, name='api-media-coverage'),
    path('api/organisations/', organisations_list_view, name='api-organisations'),
    path('api/blogs/', blog_list_view, name='api-blog-list'),
    path('api/blogs/<slug:slug>/', blog_detail_view, name='api-blog-detail'),
    path('api/blog-categories/', blog_categories_view, name='api-blog-categories'),
    path('api/contact/', contact_submit_view, name='api-contact-submit'),
    path('api/seo/', seo_settings_view, name='api-seo'),

    # SSR/Metadata-injected Frontend Routes
    path('', ssr_frontend_view, {'page_type': 'home'}, name='frontend-home'),
    path('blogs', ssr_frontend_view, {'page_type': 'blog_list'}, name='frontend-blog-list-no-slash'),
    path('blogs/', ssr_frontend_view, {'page_type': 'blog_list'}, name='frontend-blog-list'),
    path('blogs/<slug:slug>', ssr_frontend_view, {'page_type': 'blog_detail'}, name='frontend-blog-detail-no-slash'),
    path('blogs/<slug:slug>/', ssr_frontend_view, {'page_type': 'blog_detail'}, name='frontend-blog-detail'),
]

# Serve media files (replace with S3/CDN in multi-instance production)
urlpatterns += [
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]

# Catch-all for unknown frontend routes returning HTTP 404 with React 404 page
urlpatterns += [
    re_path(r'^(?!api/|admin/|media/|static/|ckeditor5/).*$', ssr_frontend_view, {'page_type': 'not_found'}),
]
