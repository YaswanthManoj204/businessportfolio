import json
from html import escape
from pathlib import Path
from django.conf import settings
from django.http import HttpResponse, HttpResponsePermanentRedirect
from django.utils import timezone
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from apps.blog.models import BlogPost, SlugRedirect
from apps.core.models import PersonalProfile, SiteSettings, SocialLink
from .models import GlobalSEO, HomepageSEO, BlogListingSEO
from .serializers import GlobalSEOSerializer, HomepageSEOSerializer, BlogListingSEOSerializer


@api_view(['GET'])
@permission_classes([AllowAny])
def seo_settings_view(request):
    ctx = {'request': request}
    return Response({
        'global': GlobalSEOSerializer(GlobalSEO.get_solo(), context=ctx).data,
        'homepage': HomepageSEOSerializer(HomepageSEO.get_solo(), context=ctx).data,
        'blog_listing': BlogListingSEOSerializer(BlogListingSEO.get_solo(), context=ctx).data,
    })


def _get_base_url(global_seo: GlobalSEO, request) -> str:
    if global_seo.base_url:
        return global_seo.base_url.rstrip('/')
    return f'{request.scheme}://{request.get_host()}'


@api_view(['GET'])
@permission_classes([AllowAny])
def sitemap_xml_view(request):
    global_seo = GlobalSEO.get_solo()
    base_url = _get_base_url(global_seo, request)

    urls = [
        f'  <url>\n    <loc>{escape(base_url)}/</loc>\n    <changefreq>weekly</changefreq>\n    <priority>1.0</priority>\n  </url>',
        f'  <url>\n    <loc>{escape(base_url)}/blogs</loc>\n    <changefreq>daily</changefreq>\n    <priority>0.9</priority>\n  </url>',
    ]

    posts = BlogPost.objects.publicly_visible().filter(no_index=False).order_by('-published_at')
    for post in posts:
        lastmod = (post.updated_at or post.published_at or timezone.now()).strftime('%Y-%m-%d')
        urls.append(
            f'  <url>\n'
            f'    <loc>{escape(base_url)}/blogs/{escape(post.slug)}</loc>\n'
            f'    <lastmod>{lastmod}</lastmod>\n'
            f'    <changefreq>monthly</changefreq>\n'
            f'    <priority>0.8</priority>\n'
            f'  </url>'
        )

    xml_content = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + '\n'.join(urls)
        + '\n</urlset>\n'
    )
    return HttpResponse(xml_content, content_type='application/xml; charset=utf-8')


def robots_txt_view(request):
    global_seo = GlobalSEO.get_solo()
    base_url = _get_base_url(global_seo, request)
    if not global_seo.allow_indexing:
        content = 'User-agent: *\nDisallow: /\n'
    else:
        content = (
            'User-agent: *\n'
            'Allow: /\n'
            'Disallow: /admin/\n'
            'Disallow: /api/\n\n'
            f'Sitemap: {base_url}/sitemap.xml\n'
        )
    return HttpResponse(content, content_type='text/plain; charset=utf-8')


def _abs_media_url(image_field, base_url: str) -> str:
    if not image_field:
        return ''
    url = image_field.url
    if url.startswith('http://') or url.startswith('https://'):
        return url
    return f'{base_url}{url}'


def _build_head_tags(meta: dict) -> str:
    robots_parts = []
    if meta.get('no_index'):
        robots_parts.append('noindex')
    else:
        robots_parts.append('index')
    if meta.get('no_follow'):
        robots_parts.append('nofollow')
    else:
        robots_parts.append('follow')
    robots_content = ', '.join(robots_parts)

    lines = [
        f'<title>{escape(meta["title"])}</title>',
        f'<meta name="description" content="{escape(meta["description"])}" />',
        f'<meta name="robots" content="{escape(robots_content)}" />',
        f'<link rel="canonical" href="{escape(meta["canonical_url"])}" />',
        f'<meta property="og:type" content="{escape(meta.get("og_type", "website"))}" />',
        f'<meta property="og:title" content="{escape(meta["og_title"])}" />',
        f'<meta property="og:description" content="{escape(meta["og_description"])}" />',
        f'<meta property="og:url" content="{escape(meta["canonical_url"])}" />',
        f'<meta name="twitter:card" content="{escape(meta.get("twitter_card", "summary_large_image"))}" />',
        f'<meta name="twitter:title" content="{escape(meta["og_title"])}" />',
        f'<meta name="twitter:description" content="{escape(meta["og_description"])}" />',
    ]
    if meta.get('og_image'):
        lines.append(f'<meta property="og:image" content="{escape(meta["og_image"])}" />')
        lines.append(f'<meta name="twitter:image" content="{escape(meta["og_image"])}" />')
    if meta.get('google_verification'):
        lines.append(f'<meta name="google-site-verification" content="{escape(meta["google_verification"])}" />')
    if meta.get('bing_verification'):
        lines.append(f'<meta name="msvalidate.01" content="{escape(meta["bing_verification"])}" />')
    if meta.get('favicon'):
        lines.append(f'<link rel="icon" href="{escape(meta["favicon"])}" />')
    for ld in meta.get('json_ld', []):
        lines.append(f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    return '\n    '.join(lines)


def ssr_frontend_view(request, page_type='home', slug=None):
    """
    Serves the built React SPA shell with server-injected SEO metadata, JSON-LD,
    semantic fallback HTML for crawlers, and genuine HTTP 404/301 status codes.
    """
    global_seo = GlobalSEO.get_solo()
    site_settings = SiteSettings.get_solo()
    profile = PersonalProfile.get_solo()
    base_url = _get_base_url(global_seo, request)
    favicon_url = _abs_media_url(site_settings.favicon, base_url)
    default_og_img = _abs_media_url(global_seo.default_og_image or profile.hero_portrait, base_url)

    status_code = 200
    crawler_html = ''
    meta = {
        'title': global_seo.site_title,
        'description': global_seo.default_meta_description,
        'canonical_url': f'{base_url}/',
        'og_type': 'website',
        'og_title': global_seo.default_og_title or global_seo.site_title,
        'og_description': global_seo.default_og_description or global_seo.default_meta_description,
        'og_image': default_og_img,
        'twitter_card': 'summary_large_image',
        'no_index': not global_seo.allow_indexing,
        'no_follow': False,
        'google_verification': global_seo.google_verification_token,
        'bing_verification': global_seo.bing_verification_token,
        'favicon': favicon_url,
        'json_ld': [],
    }

    if page_type == 'home':
        home_seo = HomepageSEO.get_solo()
        meta['title'] = home_seo.seo_title or global_seo.site_title
        meta['description'] = home_seo.meta_description or global_seo.default_meta_description
        meta['canonical_url'] = home_seo.canonical_url or f'{base_url}/'
        meta['og_title'] = home_seo.og_title or meta['title']
        meta['og_description'] = home_seo.og_description or meta['description']
        meta['og_image'] = _abs_media_url(home_seo.og_image, base_url) or default_og_img
        meta['twitter_card'] = home_seo.twitter_card_type
        meta['no_index'] = (not global_seo.allow_indexing) or home_seo.no_index
        meta['no_follow'] = home_seo.no_follow

        if home_seo.enable_structured_data:
            social_urls = list(SocialLink.objects.filter(is_active=True).values_list('url', flat=True))
            person_ld = {
                '@context': 'https://schema.org',
                '@type': 'Person',
                'name': profile.full_name,
                'jobTitle': profile.designation,
                'worksFor': {'@type': 'Organization', 'name': profile.company_name},
                'url': f'{base_url}/',
                'description': profile.hero_subheadline,
                'sameAs': social_urls,
            }
            if profile.hero_portrait:
                person_ld['image'] = _abs_media_url(profile.hero_portrait, base_url)
            website_ld = {
                '@context': 'https://schema.org',
                '@type': 'WebSite',
                'name': site_settings.site_name,
                'url': f'{base_url}/',
            }
            profile_page_ld = {
                '@context': 'https://schema.org',
                '@type': 'ProfilePage',
                'mainEntity': person_ld,
            }
            meta['json_ld'] = [website_ld, profile_page_ld]

        crawler_html = (
            f'<main data-ssr-preview="true">'
            f'<h1>{escape(profile.full_name)} — {escape(profile.designation)}</h1>'
            f'<p>{escape(profile.hero_headline)}</p>'
            f'<p>{escape(profile.hero_subheadline)}</p>'
            f'<p>{escape(profile.biography)}</p>'
            f'</main>'
        )

    elif page_type == 'blog_list':
        blog_seo = BlogListingSEO.get_solo()
        meta['title'] = blog_seo.seo_title or f'Journal — {profile.full_name}'
        meta['description'] = blog_seo.meta_description or global_seo.default_meta_description
        meta['canonical_url'] = blog_seo.canonical_url or f'{base_url}/blogs'
        meta['og_title'] = blog_seo.og_title or meta['title']
        meta['og_description'] = blog_seo.og_description or meta['description']
        meta['og_image'] = _abs_media_url(blog_seo.og_image, base_url) or default_og_img
        meta['no_index'] = (not global_seo.allow_indexing) or blog_seo.no_index
        meta['no_follow'] = blog_seo.no_follow
        meta['json_ld'] = [{
            '@context': 'https://schema.org',
            '@type': 'BreadcrumbList',
            'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': f'{base_url}/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'Journal', 'item': f'{base_url}/blogs'},
            ],
        }]
        recent = BlogPost.objects.publicly_visible()[:5]
        items_html = ''.join(
            f'<li><a href="/blogs/{escape(p.slug)}">{escape(p.title)}</a> — {escape(p.excerpt)}</li>'
            for p in recent
        )
        crawler_html = f'<main data-ssr-preview="true"><h1>{escape(meta["title"])}</h1><ul>{items_html}</ul></main>'

    elif page_type == 'blog_detail' and slug:
        preview_token = request.GET.get('preview', '').strip()
        post = BlogPost.objects.select_related('author', 'category').filter(slug=slug).first()
        if not post:
            redir = SlugRedirect.objects.select_related('post').filter(old_slug=slug).first()
            if redir and redir.post.is_publicly_visible:
                return HttpResponsePermanentRedirect(f'/blogs/{redir.post.slug}')
            status_code = 404
        elif not post.is_publicly_visible and not (preview_token and str(post.preview_token) == preview_token):
            status_code = 404
        else:
            meta['title'] = post.seo_title or f'{post.title} — {profile.full_name}'
            meta['description'] = post.seo_description or post.excerpt
            meta['canonical_url'] = post.canonical_url or f'{base_url}/blogs/{post.slug}'
            meta['og_type'] = 'article'
            meta['og_title'] = post.og_title or post.seo_title or post.title
            meta['og_description'] = post.og_description or post.seo_description or post.excerpt
            meta['og_image'] = _abs_media_url(post.og_image or post.featured_image, base_url) or default_og_img
            meta['twitter_card'] = post.twitter_card_type
            meta['no_index'] = (not global_seo.allow_indexing) or post.no_index or bool(preview_token)
            meta['no_follow'] = post.no_follow

            if post.is_publicly_visible:
                article_ld = {
                    '@context': 'https://schema.org',
                    '@type': 'BlogPosting',
                    'headline': post.title,
                    'description': post.excerpt,
                    'author': {'@type': 'Person', 'name': post.author.name},
                    'datePublished': post.published_at.isoformat() if post.published_at else '',
                    'dateModified': post.updated_at.isoformat(),
                    'mainEntityOfPage': {'@type': 'WebPage', '@id': meta['canonical_url']},
                }
                if meta['og_image']:
                    article_ld['image'] = meta['og_image']
                breadcrumb_ld = {
                    '@context': 'https://schema.org',
                    '@type': 'BreadcrumbList',
                    'itemListElement': [
                        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': f'{base_url}/'},
                        {'@type': 'ListItem', 'position': 2, 'name': 'Journal', 'item': f'{base_url}/blogs'},
                        {'@type': 'ListItem', 'position': 3, 'name': post.title, 'item': meta['canonical_url']},
                    ],
                }
                meta['json_ld'] = [article_ld, breadcrumb_ld]

            crawler_html = (
                f'<main data-ssr-preview="true">'
                f'<article><h1>{escape(post.title)}</h1>'
                f'<p>{escape(post.excerpt)}</p>'
                f'<div>{post.content}</div></article>'
                f'</main>'
            )

    else:
        status_code = 404

    if status_code == 404:
        meta['title'] = f'Page Not Found — {site_settings.site_name}'
        meta['description'] = 'The requested page or article could not be found.'
        meta['no_index'] = True
        meta['no_follow'] = True
        crawler_html = '<main data-ssr-preview="true"><h1>404 — Page Not Found</h1></main>'

    dist_index = Path(settings.FRONTEND_DIST_DIR) / 'index.html'
    head_tags = _build_head_tags(meta)

    if dist_index.exists():
        html = dist_index.read_text(encoding='utf-8')
        html = html.replace('<!-- SEO_HEAD_PLACEHOLDER -->', head_tags)
        html = html.replace('<div id="root"></div>', f'<div id="root">{crawler_html}</div>')
        return HttpResponse(html, status=status_code, content_type='text/html; charset=utf-8')

    # Fallback when frontend hasn't been built yet
    fallback = (
        f'<!doctype html>\n<html lang="{escape(global_seo.language_code)}">\n<head>\n'
        f'    <meta charset="UTF-8" />\n'
        f'    <meta name="viewport" content="width=device-width, initial-scale=1.0" />\n'
        f'    {head_tags}\n'
        f'</head>\n<body>\n    <div id="root">{crawler_html}</div>\n</body>\n</html>'
    )
    return HttpResponse(fallback, status=status_code, content_type='text/html; charset=utf-8')
