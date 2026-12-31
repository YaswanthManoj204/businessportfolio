from datetime import date, datetime, timezone as dt_timezone
from django.core.management.base import BaseCommand
from django.utils import timezone
from apps.core.models import (
    SiteSettings,
    BrandingSettings,
    SectionVisibility,
    PersonalProfile,
    SocialLink,
)
from apps.portfolio.models import (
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
from apps.blog.models import Author, Category, Tag, BlogPost
from apps.seo.models import GlobalSEO, HomepageSEO, BlogListingSEO


class Command(BaseCommand):
    help = 'Seeds H.M Sainudeen & M/S Mirax Gold and Diamonds LLC portfolio data if not already present.'

    def add_arguments(self, parser):
        parser.add_argument('--force', action='store_true', help='Overwrite existing portfolio data.')

    def handle(self, *args, **options):
        profile = PersonalProfile.get_solo()
        if not options['force'] and profile.full_name == 'H.M Sainudeen' and not profile.is_demo_data:
            self.stdout.write('Portfolio data for H.M Sainudeen already present; skipping.')
            return

        self.stdout.write('Seeding H.M Sainudeen & M/S Mirax Gold and Diamonds LLC portfolio data...')

        # 1. Site Settings & Section Visibility
        site = SiteSettings.get_solo()
        site.site_name = 'H.M Sainudeen'
        site.tagline = 'Founder & Managing Director, M/S Mirax Gold and Diamonds LLC — Dubai, UAE'
        site.footer_note = (
            'Custom-made Gold & Diamond Jewellery Wholesale in Dubai, UAE, '
            'paired with over a decade of CSR and humanitarian leadership.'
        )
        site.copyright_holder = 'H.M Sainudeen'
        site.enable_live_contact_links = False
        site.is_demo_data = False
        site.save()

        BrandingSettings.get_solo()

        vis = SectionVisibility.get_solo()
        vis.show_about = True
        vis.show_stats = True
        vis.show_services = True
        vis.show_ventures = True
        vis.show_journey = True
        vis.show_achievements = True
        vis.show_projects = False
        vis.show_testimonials = False
        vis.show_media_coverage = True
        vis.show_organisations = True
        vis.show_contact = True
        vis.save()

        # 2. Personal Profile
        profile.full_name = 'H.M Sainudeen'
        profile.designation = 'Founder & Managing Director'
        profile.company_name = 'M/S Mirax Gold and Diamonds LLC'
        profile.location = 'Dubai, United Arab Emirates'
        profile.hero_headline = 'Crafting bespoke gold and diamond excellence in the heart of Dubai.'
        profile.hero_subheadline = (
            'Founder of M/S Mirax Gold and Diamonds LLC—one of the fastest-growing custom gold and '
            'diamond jewellery wholesalers in the UAE—and a recognised CSR activist and international awardee.'
        )
        profile.hero_cta_primary_text = 'Get in Touch'
        profile.hero_cta_secondary_text = 'Explore Ventures'
        profile.hero_portrait.name = 'portfolio/sainudeen-portrait.jpg'
        profile.hero_portrait_alt = 'Portrait of H.M Sainudeen'
        profile.about_heading = 'Brilliance in design. Commitment to humanity.'
        profile.about_lead = (
            'From international recognition as the Youngest Business Person and Pravasi Bharathi '
            'Award laureate to building a premier custom gold and diamond wholesale house in Dubai.'
        )
        profile.biography = (
            'Established in 2024 in Dubai, United Arab Emirates, M/S Mirax Gold and Diamonds LLC—led by '
            'H.M Sainudeen—has rapidly emerged as one of the fastest-growing '
            'wholesalers in the UAE gold and diamond jewellery segment. The company focuses on custom-made, '
            'lightweight, and designer gold and diamond ornaments tailored for Dubai retailers.\n\n'
            'Beyond enterprise, Mr. H.M. Sainudeen has been recognised for over a decade as one of the most '
            'active CSR contributors in his community, serving humanity and extending a helping hand to the '
            'poor and needy. His leadership has been honoured with the Global Excellence Award for the Youngest '
            'Business Person by the Global Malayalee Council and the 9th Pravasi Bharathi (Kerala) Award in '
            'Trivandrum in January 2011.'
        )
        profile.personal_philosophy = (
            'Lasting enterprise unites brilliance in craftsmanship with consistent service to society—delivering '
            'certified quality to partners while uplifting those in need.'
        )
        profile.business_approach = (
            'We present Dubai retailers with the latest ornament designs, secure design approval and orders, '
            'manufacture custom lightweight pieces within 20–30 days, and complete standardisation and '
            'Gemological Institute of India (GII) certification prior to delivery in Dubai.'
        )
        profile.about_image.name = 'portfolio/sainudeen-dubai-center.jpg'
        profile.about_image_alt = 'H.M Sainudeen in Dubai with business registration certificate'
        profile.years_of_experience = 15
        profile.contact_heading = 'Connect & Wholesale Enquiries'
        profile.contact_intro = (
            'For custom gold and diamond jewellery wholesale partnerships in Dubai or business '
            'correspondence with M/S Mirax Gold and Diamonds LLC, please submit an enquiry below.'
        )
        profile.email = ''
        profile.phone = ''
        profile.whatsapp_number = ''
        profile.office_address = 'Dubai, United Arab Emirates'
        profile.is_demo_data = False
        profile.save()

        # 3. Clear Demo Social Links
        SocialLink.objects.all().delete()

        # 4. Statistics
        Statistic.objects.all().delete()
        Statistic.objects.bulk_create([
            Statistic(label='Mirax Gold & Diamonds Established', value=2024, suffix='', display_order=1, is_demo_data=False),
            Statistic(label='Manufacturing & GII Certification Cycle', value=30, prefix='20–', suffix=' Days', display_order=2, is_demo_data=False),
            Statistic(label='Years of CSR & Humanitarian Service', value=10, suffix='+', display_order=3, is_demo_data=False),
            Statistic(label='Major Business & Pravasi Awards', value=2, suffix='', display_order=4, is_demo_data=False),
        ])

        # 5. Services
        Service.objects.all().delete()
        Service.objects.bulk_create([
            Service(
                number_label='01',
                title='Custom-Made Gold & Diamond Ornaments',
                short_summary='Bespoke wholesale jewellery collections tailored to the evolving demand of Dubai retailers.',
                description=(
                    'M/S Mirax Gold and Diamonds LLC specialises in custom-made gold and diamond ornaments, '
                    'segregated across product segments by item, model, gender, and material.'
                ),
                enquiry_cta_text='Enquire About Custom Orders',
                display_order=1,
                is_demo_data=False,
            ),
            Service(
                number_label='02',
                title='Lightweight & Designer Craftsmanship',
                short_summary='Brilliance in designing and carefully crafted lightweight designer pieces that stand apart.',
                description=(
                    'Our differentiation lies in combining visual brilliance with carefully engineered, '
                    'lightweight designer-made pieces crafted for modern retail appeal across the UAE.'
                ),
                enquiry_cta_text='Explore Collections',
                display_order=2,
                is_demo_data=False,
            ),
            Service(
                number_label='03',
                title='20–30 Day Manufacturing & Dubai Delivery',
                short_summary='Streamlined presentation, design approval, production, and direct delivery to Dubai retailers.',
                description=(
                    'We present retailers in Dubai with the latest ornament designs, secure design approval and orders, '
                    'and send approved designs to our manufacturing facility for completion within 20–30 days.'
                ),
                enquiry_cta_text='Discuss Retail Partnership',
                display_order=3,
                is_demo_data=False,
            ),
            Service(
                number_label='04',
                title='Standardisation & GII Certification',
                short_summary='Every piece undergoes standardisation and Gemological Institute of India certification before delivery.',
                description=(
                    'Following manufacturing, each carefully crafted ornament goes through strict standardisation '
                    'and the Gemological Institute of India (GII) certification process before final delivery in Dubai.'
                ),
                enquiry_cta_text='Verify Quality Standards',
                display_order=4,
                is_demo_data=False,
            ),
        ])

        # 6. Business Ventures
        BusinessVenture.objects.all().delete()
        BusinessVenture.objects.create(
            name='M/S Mirax Gold and Diamonds LLC',
            industry='Gold & Diamond Jewellery Wholesale',
            role='Founder & Managing Director',
            founded_year='2024',
            description=(
                'Established in 2024 in the United Arab Emirates, M/S Mirax Gold and Diamonds LLC is one of the '
                'fastest-growing wholesalers in the Gold and Diamond Jewellery segment. Focusing on custom-made, '
                'lightweight, and designer ornaments, the company presents Dubai retailers with the latest designs, '
                'completes manufacturing in 20–30 days, and delivers after standardisation and Gemological Institute '
                'of India (GII) certification across segments by item, model, gender, and material.'
            ),
            display_order=1,
            is_demo_data=False,
        )

        # 7. Professional Journey
        JourneyMilestone.objects.all().delete()
        JourneyMilestone.objects.bulk_create([
            JourneyMilestone(
                year='2024 — Present',
                title='Founder & Managing Director',
                organisation='M/S Mirax Gold and Diamonds LLC',
                location='Dubai, United Arab Emirates',
                description=(
                    'Established and scaled a fast-growing UAE wholesale gold and diamond jewellery enterprise '
                    'specialising in custom lightweight designer ornaments and GII-certified delivery.'
                ),
                display_order=1,
                is_demo_data=False,
            ),
            JourneyMilestone(
                year='2011 — Present',
                title='CSR Activist & Community Leader',
                organisation='Humanitarian & Social Welfare Initiatives',
                location='Kerala & International',
                description=(
                    'Recognised for over a decade as one of the largest CSR activists in the region, extending '
                    'consistent support to the poor and needy.'
                ),
                display_order=2,
                is_demo_data=False,
            ),
            JourneyMilestone(
                year='January 2011',
                title='9th Pravasi Bharathi (Kerala) Award Recipient',
                organisation='Pravasi Bharathi Day Celebrations',
                location='Mascot Hotel, Trivandrum',
                description=(
                    'Honoured as Dr. Hilur M. Sainudeen (Moscow) at the 9th Pravasi Bharathi (Kerala) Awards '
                    'valedictory ceremony, receiving the award from Minister Sri N.K. Premachandran.'
                ),
                display_order=3,
                is_demo_data=False,
            ),
            JourneyMilestone(
                year='Global Recognition',
                title='Global Excellence Award — Youngest Business Person',
                organisation='Global Malayalee Council',
                location='International',
                description=(
                    'Awarded the Global Excellence Award for the Youngest Business Person at the Global Malayalee '
                    'Council anniversary celebrations.'
                ),
                display_order=4,
                is_demo_data=False,
            ),
        ])

        # 8. Achievements
        Achievement.objects.all().delete()
        Achievement.objects.bulk_create([
            Achievement(
                title='Global Excellence Award — Youngest Business Person',
                awarding_organisation='Global Malayalee Council',
                year='',
                description=(
                    'Mr. H.M. Sainudeen receiving the Global Excellence Award for the Youngest Business Person '
                    'from Minister Sreemathi Teacher, Minister Jose Thettayil, and Mr. V.D. Satheesan.'
                ),
                image='portfolio/award-global-excellence.jpg',
                image_alt='Mr. H.M. Sainudeen receiving the Global Excellence Award for the Youngest Business Person',
                display_order=1,
                is_demo_data=False,
            ),
            Achievement(
                title='9th Pravasi Bharathi (Kerala) Award',
                awarding_organisation='Pravasi Bharathi Day Celebrations Committee',
                year='2011',
                description=(
                    'Awarded at Mascot Hotel, Trivandrum on 11 January 2011, presented by Minister Sri N.K. Premachandran '
                    'in the presence of Moncy Joseph and state dignitaries.'
                ),
                image='portfolio/award-pravasi-bharathi.jpg',
                image_alt='Mr. H.M. Sainudeen receiving the Pravasi Bharathi Award',
                display_order=2,
                is_demo_data=False,
            ),
            Achievement(
                title='Decade of CSR & Humanitarian Service',
                awarding_organisation='Community & Social Welfare Recognition',
                year='',
                description=(
                    'Over a decade, Mr. H.M. Sainudeen has been recognised as one of the largest CSR activists in the '
                    'area, serving humanity and the nation and helping the poor and needy.'
                ),
                image='portfolio/award-felicitation.jpg',
                image_alt='Mr. H.M. Sainudeen being felicitated for CSR and community service',
                display_order=3,
                is_demo_data=False,
            ),
        ])

        # 9. Clear Demo Projects & Testimonials
        Project.objects.all().delete()
        Testimonial.objects.all().delete()

        # 10. Media Coverage
        MediaCoverage.objects.all().delete()
        MediaCoverage.objects.create(
            publication_name='Pravasi Bharatiya Divas Celebrations 2011 — Trivandrum',
            title='9th Pravasi Bharathi (Kerala) Awards Valedictory Ceremony',
            published_date=date(2011, 1, 19),
            summary=(
                'Coverage of the 9th Pravasi Bharathi (Kerala) Awards at Mascot Hotel, Trivandrum, where '
                'Dr. Hilur M. Sainudeen received the award from Minister Sri N.K. Premachandran alongside '
                'international honourees from the USA, Moscow, London, and the UAE.'
            ),
            external_url='https://kadakkalramesh.blogspot.com/2011/01/',
            display_order=1,
            is_demo_data=False,
        )

        # 11. Associated Organisations
        Organisation.objects.all().delete()
        Organisation.objects.bulk_create([
            Organisation(
                name='M/S Mirax Gold and Diamonds LLC',
                relationship_role='Founder & Managing Director',
                display_order=1,
                is_demo_data=False,
            ),
            Organisation(
                name='Global Malayalee Council',
                relationship_role='Global Excellence Award Honouree',
                display_order=2,
                is_demo_data=False,
            ),
        ])

        # 12. Blog Posts, Author, Categories, Tags
        BlogPost.objects.all().delete()
        Author.objects.all().delete()
        Category.objects.all().delete()
        Tag.objects.all().delete()

        author = Author.objects.create(
            name='H.M Sainudeen',
            role='Founder & Managing Director, M/S Mirax Gold and Diamonds LLC',
            bio=(
                'Dubai-based gold and diamond jewellery wholesaler, Global Excellence Awardee, '
                'Pravasi Bharathi Award recipient, and long-standing CSR activist.'
            ),
            is_demo_data=False,
        )

        cat_business = Category.objects.create(
            name='Jewellery & Enterprise',
            description='Custom gold and diamond wholesale craftsmanship, certification, and UAE retail partnerships.',
            display_order=1,
        )
        cat_awards = Category.objects.create(
            name='Awards & CSR',
            description='International recognitions, Pravasi Bharathi honours, and humanitarian initiatives.',
            display_order=2,
        )

        tag_dubai = Tag.objects.create(name='Dubai Jewellery')
        tag_gii = Tag.objects.create(name='GII Certification')
        tag_csr = Tag.objects.create(name='CSR & Community')

        now = timezone.now()

        p1 = BlogPost.objects.create(
            title='M/S Mirax Gold and Diamonds LLC: Custom Jewellery Craftsmanship & GII Certification in Dubai',
            slug='mirax-gold-and-diamonds-custom-jewellery-dubai',
            excerpt=(
                'How M/S Mirax Gold and Diamonds LLC delivers custom-made, lightweight designer ornaments '
                'to Dubai retailers within 20–30 days backed by Gemological Institute of India certification.'
            ),
            content=(
                '<p>Established in 2024, <strong>M/S Mirax Gold and Diamonds LLC</strong> has grown rapidly as a '
                'wholesale partner in the Gold and Diamond Jewellery segment in the United Arab Emirates.</p>'
                '<h2>Our Differentiation: Brilliance &amp; Lightweight Design</h2>'
                '<p>We focus on the most in-demand custom-made gold and diamond ornaments, combining brilliance in '
                'design with carefully crafted, lightweight, designer-made pieces. Our product segments are structured '
                'by item, model, gender, and material to serve diverse retail needs.</p>'
                '<h2>From Design Approval to Certified Delivery in 20–30 Days</h2>'
                '<ul>'
                '<li><strong>Design Presentation &amp; Approval:</strong> Presenting Dubai retailers with the latest ornament designs and securing order approvals.</li>'
                '<li><strong>Precision Manufacturing:</strong> Sending approved designs to our manufacturing facility for crafting over 20–30 days.</li>'
                '<li><strong>Standardisation &amp; GII Certification:</strong> Completing strict standardisation and the Gemological Institute of India (GII) certification process before final delivery in Dubai.</li>'
                '</ul>'
            ),
            author=author,
            category=cat_business,
            status='published',
            is_featured=True,
            published_at=now,
            is_demo_data=False,
        )
        p1.tags.set([tag_dubai, tag_gii])

        p2 = BlogPost.objects.create(
            title='Honoured at the 9th Pravasi Bharathi Awards & A Decade of CSR Service',
            slug='pravasi-bharathi-award-and-csr-service',
            excerpt=(
                'Reflections on receiving the 9th Pravasi Bharathi (Kerala) Award in Trivandrum, the Global Excellence '
                'Award for Youngest Business Person, and over a decade of CSR activism.'
            ),
            content=(
                '<p>Over a decade, <strong>Mr. H.M. Sainudeen</strong> has been recognised as one of the largest CSR '
                'activists in his community, dedicated to serving humanity and extending a helping hand to the poor '
                'and needy.</p>'
                '<h2>9th Pravasi Bharathi (Kerala) Awards — Trivandrum</h2>'
                '<p>At the valedictory function of the 9th Pravasi Bharatiya Divas Celebrations held at Mascot Hotel, '
                'Trivandrum on 11 January 2011, Dr. Hilur M. Sainudeen received the Pravasi Bharathi Award from '
                'Minister Sri N.K. Premachandran alongside international awardees from the USA, Moscow, London, and the UAE.</p>'
                '<h2>Global Excellence Award</h2>'
                '<p>He was also honoured by the Global Malayalee Council with the Global Excellence Award for the '
                'Youngest Business Person, presented by Minister Sreemathi Teacher, Minister Jose Thettayil, and '
                'Mr. V.D. Satheesan.</p>'
            ),
            author=author,
            category=cat_awards,
            status='published',
            is_featured=False,
            published_at=datetime(2011, 1, 19, tzinfo=dt_timezone.utc),
            is_demo_data=False,
        )
        p2.tags.set([tag_csr])

        # 13. SEO Settings
        gseo = GlobalSEO.get_solo()
        gseo.site_title = 'H.M Sainudeen — M/S Mirax Gold and Diamonds LLC'
        gseo.default_meta_description = (
            'Portfolio of H.M Sainudeen, Founder & Managing Director of M/S Mirax Gold and Diamonds LLC '
            'in Dubai, UAE, Global Excellence Awardee, and CSR Activist.'
        )
        gseo.save()

        hseo = HomepageSEO.get_solo()
        hseo.seo_title = 'H.M Sainudeen — M/S Mirax Gold and Diamonds LLC'
        hseo.meta_description = (
            'Founder & Managing Director of M/S Mirax Gold and Diamonds LLC, Dubai. Custom-made lightweight gold '
            'and diamond jewellery wholesale, GII certified, and over a decade of CSR leadership.'
        )
        hseo.save()

        bseo = BlogListingSEO.get_solo()
        bseo.seo_title = 'Journal & Updates — H.M Sainudeen'
        bseo.meta_description = (
            'Articles and announcements from H.M Sainudeen on M/S Mirax Gold and Diamonds LLC, '
            'custom jewellery craftsmanship in Dubai, and CSR initiatives.'
        )
        bseo.save()

        self.stdout.write(self.style.SUCCESS('Portfolio data seeded successfully.'))
