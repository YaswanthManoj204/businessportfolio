from datetime import timedelta
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient

from apps.blog.models import Author, BlogPost, Category, SlugRedirect
from apps.core.models import PersonalProfile, SectionVisibility, SiteSettings
from apps.enquiries.models import ContactEnquiry
from apps.portfolio.models import Achievement, Service
from apps.seo.models import GlobalSEO, HomepageSEO


class BackendIntegrationTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.profile = PersonalProfile.get_solo()
        self.site = SiteSettings.get_solo()
        self.visibility = SectionVisibility.get_solo()
        self.author = Author.objects.create(name='Julian Mercer', role='Managing Partner')
        self.category = Category.objects.create(name='Strategy')

        now = timezone.now()
        self.published_post = BlogPost.objects.create(
            title='Published Essay',
            slug='published-essay',
            excerpt='Published excerpt',
            content='<p>Valid body</p><script>alert("xss")</script>',
            author=self.author,
            category=self.category,
            status='published',
            published_at=now - timedelta(days=1),
        )
        self.draft_post = BlogPost.objects.create(
            title='Draft Essay',
            slug='draft-essay',
            excerpt='Draft excerpt',
            content='<p>Draft body</p>',
            author=self.author,
            category=self.category,
            status='draft',
        )
        self.scheduled_post = BlogPost.objects.create(
            title='Future Essay',
            slug='future-essay',
            excerpt='Future excerpt',
            content='<p>Future body</p>',
            author=self.author,
            category=self.category,
            status='scheduled',
            published_at=now + timedelta(days=5),
        )

    def test_rich_text_xss_sanitization(self):
        self.assertNotIn('<script>', self.published_post.content)
        self.assertIn('<p>Valid body</p>', self.published_post.content)

    def test_blog_list_excludes_draft_and_future_scheduled(self):
        res = self.client.get(reverse('api-blog-list'))
        self.assertEqual(res.status_code, 200)
        slugs = [item['slug'] for item in res.data['results']]
        self.assertIn('published-essay', slugs)
        self.assertNotIn('draft-essay', slugs)
        self.assertNotIn('future-essay', slugs)

    def test_draft_detail_returns_404_unless_preview_token_provided(self):
        res = self.client.get(reverse('api-blog-detail', kwargs={'slug': 'draft-essay'}))
        self.assertEqual(res.status_code, 404)

        preview_res = self.client.get(
            f"/api/blogs/draft-essay/?preview={self.draft_post.preview_token}"
        )
        self.assertEqual(preview_res.status_code, 200)
        self.assertTrue(preview_res.data['is_preview'])

    def test_slug_change_creates_redirect(self):
        self.published_post.slug = 'renamed-essay'
        self.published_post.save()
        self.assertTrue(SlugRedirect.objects.filter(old_slug='published-essay').exists())

        res = self.client.get(reverse('api-blog-detail', kwargs={'slug': 'published-essay'}))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data['redirect_to_slug'], 'renamed-essay')

        ssr_res = self.client.get('/blogs/published-essay')
        self.assertEqual(ssr_res.status_code, 301)

    def test_ssr_404_for_unknown_blog_slug(self):
        res = self.client.get('/blogs/non-existent-article-xyz')
        self.assertEqual(res.status_code, 404)

    def test_sitemap_and_robots_exclude_drafts(self):
        sitemap = self.client.get('/sitemap.xml')
        self.assertEqual(sitemap.status_code, 200)
        body = sitemap.content.decode('utf-8')
        self.assertIn('/blogs/published-essay', body)
        self.assertNotIn('/blogs/draft-essay', body)
        self.assertNotIn('/blogs/future-essay', body)

        robots = self.client.get('/robots.txt')
        self.assertEqual(robots.status_code, 200)
        self.assertIn('Disallow: /admin/', robots.content.decode('utf-8'))

    def test_section_visibility_controls_homepage_payload(self):
        Achievement.objects.create(title='Award 1', awarding_organisation='Org', year='2025')
        Service.objects.create(number_label='01', title='Advisory', short_summary='Summary', description='Desc')

        res_visible = self.client.get(reverse('api-homepage'))
        self.assertEqual(len(res_visible.data['achievements']), 1)

        self.visibility.show_achievements = False
        self.visibility.save()
        res_hidden = self.client.get(reverse('api-homepage'))
        self.assertEqual(len(res_hidden.data['achievements']), 0)

    def test_contact_enquiry_validation_and_honeypot(self):
        bad = self.client.post(reverse('api-contact-submit'), {
            'full_name': 'A',
            'email': 'invalid',
            'subject': 'Hi',
            'message': 'short',
        }, format='json')
        self.assertEqual(bad.status_code, 400)

        spam = self.client.post(reverse('api-contact-submit'), {
            'full_name': 'Bot User',
            'email': 'bot@example.com',
            'subject': 'Spam Subject',
            'message': 'This is a spam message with honeypot filled.',
            'website': 'http://spam.example.com',
        }, format='json')
        self.assertEqual(spam.status_code, 400)

        good = self.client.post(reverse('api-contact-submit'), {
            'full_name': 'Eleanor Vance',
            'email': 'eleanor@example.com',
            'phone': '+44 20 7946 0000',
            'subject': 'Board Advisory Inquiry',
            'message': 'We would like to discuss a Q3 operational mandate.',
            'website': '',
        }, format='json')
        self.assertEqual(good.status_code, 201)
        self.assertEqual(ContactEnquiry.objects.count(), 1)

    def test_admin_requires_authentication(self):
        res = self.client.get('/admin/')
        self.assertEqual(res.status_code, 302)
        self.assertIn('/admin/login/', res.url)

    def test_seo_metadata_in_initial_html(self):
        home_seo = HomepageSEO.get_solo()
        home_seo.seo_title = 'Custom Executive Title'
        home_seo.save()
        GlobalSEO.get_solo()

        res = self.client.get('/')
        self.assertEqual(res.status_code, 200)
        html = res.content.decode('utf-8')
        self.assertIn('<title>Custom Executive Title</title>', html)
        self.assertIn('application/ld+json', html)
