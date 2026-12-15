from datetime import date, timedelta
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
    help = 'Loads repeatable demonstration content (clearly marked is_demo_data=True) for local development.'

    def handle(self, *args, **options):
        self.stdout.write('Seeding demonstration portfolio & blog data...')

        # 1. Site Settings & Branding
        site = SiteSettings.get_solo()
        site.site_name = 'Julian Mercer'
        site.tagline = 'Industrial Strategy, Capital Allocation & Operational Leadership'
        site.footer_note = 'Independent board advisory & private industrial partnerships across London, Zurich, and Frankfurt.'
        site.copyright_holder = 'Julian Mercer'
        site.enable_live_contact_links = False
        site.is_demo_data = True
        site.save()

        BrandingSettings.get_solo()
        SectionVisibility.get_solo()

        # 2. Personal Profile
        profile = PersonalProfile.get_solo()
        profile.full_name = 'Julian Mercer'
        profile.designation = 'Managing Partner & Industrial Advisor'
        profile.company_name = 'Mercer & Co. Industrial Partners'
        profile.location = 'London & Zurich'
        profile.hero_headline = 'Stewarding enduring industrial enterprises through complexity.'
        profile.hero_subheadline = (
            'Over two decades advising founders, boards, and private capital on operational '
            'turnarounds, cross-border acquisitions, and long-horizon value creation.'
        )
        profile.hero_cta_primary_text = 'Arrange a Conversation'
        profile.hero_cta_secondary_text = 'Explore Ventures'
        profile.hero_portrait.name = 'demo/portrait-hero.jpg'
        profile.hero_portrait_alt = 'Portrait of Julian Mercer, Managing Partner at Mercer & Co.'
        profile.about_heading = 'Discipline over noise. Substance over scale.'
        profile.about_lead = (
            'True operational resilience is rarely built in boardroom presentations; it is forged '
            'on the factory floor, in disciplined capital allocation, and in patient governance.'
        )
        profile.biography = (
            'Julian Mercer began his career in precision manufacturing engineering in Stuttgart before '
            'leading operational restructurings across Northern Europe. In 2014, he founded Mercer & Co. '
            'Industrial Partners to bridge the gap between institutional capital and mid-market engineering '
            'businesses navigating generational transition, supply-chain realignment, and decarbonisation.\n\n'
            'He currently serves on the boards of three European industrial groups and advises family-owned '
            'enterprises on governance, succession, and cross-border M&A.'
        )
        profile.personal_philosophy = (
            'Every enduring business rests on three quiet pillars: unit-economic clarity, accountable '
            'leadership, and respect for technical craft.'
        )
        profile.business_approach = (
            'We partner selectively with mid-market industrial and infrastructure businesses where '
            'hands-on operational depth outperforms financial engineering.'
        )
        profile.about_image.name = 'demo/office-about.jpg'
        profile.about_image_alt = 'Mercer & Co. advisory studio in St James’s Square'
        profile.years_of_experience = 22
        profile.contact_heading = 'Initiate a Private Discussion'
        profile.contact_intro = (
            'For board advisory mandates, co-investment inquiries, or speaking invitations, '
            'please reach out directly or submit an enquiry below.'
        )
        profile.email = 'office@mercer-partners.example'
        profile.phone = '+44 20 7946 0192'
        profile.whatsapp_number = '442079460192'
        profile.office_address = '14 St James’s Square, London SW1Y 4LB, United Kingdom'
        profile.is_demo_data = True
        profile.save()

        # 3. Social Links
        SocialLink.objects.filter(is_demo_data=True).delete()
        SocialLink.objects.bulk_create([
            SocialLink(platform='linkedin', label='LinkedIn', url='https://linkedin.com', display_order=1, is_demo_data=True),
            SocialLink(platform='x', label='X / Twitter', url='https://x.com', display_order=2, is_demo_data=True),
            SocialLink(platform='substack', label='Journal Notes', url='https://substack.com', display_order=3, is_demo_data=True),
        ])

        # 4. Statistics
        Statistic.objects.filter(is_demo_data=True).delete()
        Statistic.objects.bulk_create([
            Statistic(label='Years in Industrial Leadership', value=22, suffix='+', display_order=1, is_demo_data=True),
            Statistic(label='Operating Businesses Established', value=6, suffix='', display_order=2, is_demo_data=True),
            Statistic(label='Cross-Border Mandates Completed', value=48, suffix='+', display_order=3, is_demo_data=True),
            Statistic(label='Combined Enterprise Value Advised', value=1, prefix='€', suffix='.4B', display_order=4, is_demo_data=True),
        ])

        # 5. Services
        Service.objects.filter(is_demo_data=True).delete()
        Service.objects.bulk_create([
            Service(
                number_label='01',
                title='Operational Turnaround & Margin Architecture',
                short_summary='Restoring cash generation, plant productivity, and working-capital discipline in complex manufacturing businesses.',
                description=(
                    'We embed alongside executive teams to diagnose structural margin leakage across procurement, '
                    'plant utilisation, and commercial pricing. Rather than prescribing generic cost-cutting, we '
                    'rebuild unit-level accountability and supply-chain resilience.'
                ),
                image='demo/venture-industrial.jpg',
                image_alt='Precision manufacturing facility at dusk',
                enquiry_cta_text='Discuss Operational Mandate',
                display_order=1,
                is_demo_data=True,
            ),
            Service(
                number_label='02',
                title='Cross-Border M&A & Post-Merger Integration',
                short_summary='Commercial diligence, carve-out execution, and cultural integration across DACH, UK, and Nordic markets.',
                description=(
                    'Acquisitions fail in the first 180 days of integration. We lead operational due diligence '
                    'prior to signing and remain accountable through Day-100 stabilisation, ERP harmonisation, '
                    'and leadership alignment.'
                ),
                image='demo/venture-infrastructure.jpg',
                image_alt='European maritime logistics and energy terminal',
                enquiry_cta_text='Discuss M&A Advisory',
                display_order=2,
                is_demo_data=True,
            ),
            Service(
                number_label='03',
                title='Founder Succession & Board Governance',
                short_summary='Structuring independent boards and executive transitions for second- and third-generation industrial families.',
                description=(
                    'Transitioning a founder-led enterprise requires preserving institutional craft while '
                    'introducing professional governance. We design board charters, incentive structures, and '
                    'leadership handovers that protect legacy and capital.'
                ),
                image='demo/office-about.jpg',
                image_alt='Executive boardroom and advisory studio',
                enquiry_cta_text='Discuss Governance Mandate',
                display_order=3,
                is_demo_data=True,
            ),
            Service(
                number_label='04',
                title='Selective Principal Co-Investment',
                short_summary='Patient minority and control capital alongside aligned operators in essential industrial niches.',
                description=(
                    'Through Mercer & Co. Industrial Partners, we deploy long-horizon capital into asset-backed '
                    'engineering, grid infrastructure, and specialised logistics platforms without artificial exit clocks.'
                ),
                image='demo/speaking-event.jpg',
                image_alt='Julian Mercer addressing European industrial forum',
                enquiry_cta_text='Explore Co-Investment',
                display_order=4,
                is_demo_data=True,
            ),
        ])

        # 6. Business Ventures
        BusinessVenture.objects.filter(is_demo_data=True).delete()
        BusinessVenture.objects.bulk_create([
            BusinessVenture(
                name='Mercer & Co. Industrial Partners',
                industry='Private Industrial Advisory & Capital',
                role='Founder & Managing Partner',
                founded_year='2014',
                description=(
                    'An independent advisory and principal investment partnership focused on European mid-market '
                    'manufacturing, precision engineering, and energy-transition infrastructure.'
                ),
                cover_image='demo/office-about.jpg',
                cover_image_alt='Mercer & Co. London office',
                website_url='https://example.com/mercer-partners',
                display_order=1,
                is_demo_data=True,
            ),
            BusinessVenture(
                name='Nordvik Precision Systems',
                industry='Automated Industrial Components',
                role='Non-Executive Chairman',
                founded_year='2018',
                description=(
                    'Designer and manufacturer of high-tolerance hydraulic and thermal subsystems serving '
                    'clean-energy turbines and maritime propulsion across Northern Europe.'
                ),
                cover_image='demo/venture-industrial.jpg',
                cover_image_alt='Nordvik Precision Systems engineering facility',
                website_url='https://example.com/nordvik-precision',
                display_order=2,
                is_demo_data=True,
            ),
            BusinessVenture(
                name='RheinPort Logistics Group',
                industry='Intermodal Freight & Cold-Chain Infrastructure',
                role='Lead Investor & Board Director',
                founded_year='2021',
                description=(
                    'Inland waterway and rail-linked terminal operator decarbonising bulk and temperature-controlled '
                    'freight corridors between Rotterdam, Basel, and Zurich.'
                ),
                cover_image='demo/venture-infrastructure.jpg',
                cover_image_alt='RheinPort Logistics terminal at dawn',
                website_url='https://example.com/rheinport',
                display_order=3,
                is_demo_data=True,
            ),
        ])

        # 7. Professional Journey
        JourneyMilestone.objects.filter(is_demo_data=True).delete()
        JourneyMilestone.objects.bulk_create([
            JourneyMilestone(
                year='2021 — Present',
                title='Lead Investor & Board Director',
                organisation='RheinPort Logistics Group',
                location='Zurich & Rotterdam',
                description='Led the carve-out and operational modernisation of three intermodal river terminals.',
                display_order=1,
                is_demo_data=True,
            ),
            JourneyMilestone(
                year='2018 — Present',
                title='Non-Executive Chairman',
                organisation='Nordvik Precision Systems',
                location='Gothenburg',
                description='Guided international expansion into Germany and doubled EBITDA margin over four years.',
                display_order=2,
                is_demo_data=True,
            ),
            JourneyMilestone(
                year='2014 — Present',
                title='Founder & Managing Partner',
                organisation='Mercer & Co. Industrial Partners',
                location='London',
                description='Established independent advisory and co-investment platform serving European industrial leaders.',
                display_order=3,
                is_demo_data=True,
            ),
            JourneyMilestone(
                year='2009 — 2014',
                title='Director of European Operations',
                organisation='Kessler-Vogt Industrial Holdings',
                location='Frankfurt',
                description='Oversaw 11 manufacturing plants and 3,400 employees through post-2008 restructuring.',
                display_order=4,
                is_demo_data=True,
            ),
            JourneyMilestone(
                year='2004 — 2009',
                title='Senior Engagement Manager',
                organisation='Bauer & Associates Strategy',
                location='Munich',
                description='Advised industrial conglomerates on capital allocation, plant footprints, and M&A.',
                display_order=5,
                is_demo_data=True,
            ),
        ])

        # 8. Achievements (Demonstration)
        Achievement.objects.filter(is_demo_data=True).delete()
        Achievement.objects.bulk_create([
            Achievement(
                title='European Industrial Turnaround of the Year (Demonstration)',
                awarding_organisation='Continental Manufacturing Forum',
                year='2023',
                description='Recognised for the 24-month operational stabilisation of a multi-site precision engineering group.',
                display_order=1,
                is_demo_data=True,
            ),
            Achievement(
                title='Keynote Fellow — Sustainable Supply Chains (Demonstration)',
                awarding_organisation='Zurich Infrastructure Symposium',
                year='2022',
                description='Delivered the opening address on capital discipline in European grid and freight decarbonisation.',
                image='demo/speaking-event.jpg',
                image_alt='Julian Mercer speaking at Zurich Infrastructure Symposium',
                display_order=2,
                is_demo_data=True,
            ),
        ])

        # 9. Notable Projects (Demonstration)
        Project.objects.filter(is_demo_data=True).delete()
        Project.objects.bulk_create([
            Project(
                title='DACH Precision Tooling Carve-Out (Demo)',
                category='Cross-Border Carve-Out',
                client_or_organisation='Confidential Industrial Group',
                year='2024',
                description='Separated a €180M revenue tooling division across four German and Swiss plants in 140 days without customer disruption.',
                cover_image='demo/venture-industrial.jpg',
                cover_image_alt='Precision tooling plant exterior',
                display_order=1,
                is_demo_data=True,
            ),
            Project(
                title='Electrified River-Rail Terminal Expansion (Demo)',
                category='Infrastructure Strategy',
                client_or_organisation='RheinPort Logistics Group',
                year='2023',
                description='Structured €65M capex programme for automated gantry cranes and shore-power berths.',
                cover_image='demo/venture-infrastructure.jpg',
                cover_image_alt='Electrified maritime logistics terminal',
                display_order=2,
                is_demo_data=True,
            ),
        ])

        # 10. Testimonials (Demonstration — clearly labelled)
        Testimonial.objects.filter(is_demo_data=True).delete()
        Testimonial.objects.bulk_create([
            Testimonial(
                client_name='Henrik Lindholm (Demo)',
                designation='Chief Executive Officer',
                company_name='Nordvik Precision Systems',
                quote=(
                    'Julian brings a rare combination of shop-floor pragmatism and boardroom clarity. '
                    'He asks the two questions nobody else thought to ask, and stays until the execution is real.'
                ),
                display_order=1,
                is_demo_data=True,
            ),
            Testimonial(
                client_name='Claire Beaumont (Demo)',
                designation='Managing Director',
                company_name='Alpen Capital Partners',
                quote=(
                    'In complex industrial carve-outs, Julian is our first call. His operational diligence '
                    'consistently uncovers both risks and margin levers that financial models miss.'
                ),
                display_order=2,
                is_demo_data=True,
            ),
        ])

        # 11. Media Coverage (Demonstration)
        MediaCoverage.objects.filter(is_demo_data=True).delete()
        MediaCoverage.objects.bulk_create([
            MediaCoverage(
                publication_name='European Industrial Review (Demo)',
                title='Why Patient Capital Is Returning to Heavy Engineering',
                published_date=date(2025, 11, 12),
                summary='An interview examining reshoring economics, skilled labour retention, and mid-market governance.',
                cover_image='demo/speaking-event.jpg',
                cover_image_alt='Forum keynote interview',
                external_url='https://example.com/interview-1',
                display_order=1,
                is_demo_data=True,
            ),
            MediaCoverage(
                publication_name='Zurich Economic Quarterly (Demo)',
                title='The Quiet Discipline of Working-Capital Turnarounds',
                published_date=date(2025, 6, 4),
                summary='Julian Mercer outlines how mid-sized manufacturers can unlock liquidity without starving R&D.',
                external_url='https://example.com/interview-2',
                display_order=2,
                is_demo_data=True,
            ),
        ])

        # 12. Associated Organisations (Demonstration)
        Organisation.objects.filter(is_demo_data=True).delete()
        Organisation.objects.bulk_create([
            Organisation(name='European Institute of Industrial Governance (Demo)', relationship_role='Advisory Fellow', display_order=1, is_demo_data=True),
            Organisation(name='British-Swiss Chamber of Commerce (Demo)', relationship_role='Member', display_order=2, is_demo_data=True),
            Organisation(name='Nordic Manufacturing Council (Demo)', relationship_role='Board Advisor', display_order=3, is_demo_data=True),
        ])

        # 13. Blog Authors, Categories, Tags, and Articles
        author, _ = Author.objects.get_or_create(
            name='Julian Mercer',
            defaults={
                'role': 'Managing Partner, Mercer & Co.',
                'bio': 'Industrial advisor and principal investor focused on European manufacturing, governance, and capital allocation.',
                'avatar': 'demo/portrait-hero.jpg',
                'avatar_alt': 'Julian Mercer',
                'is_demo_data': True,
            },
        )

        cat_strategy, _ = Category.objects.get_or_create(name='Industrial Strategy', defaults={'description': 'Operating models, plant economics, and supply-chain resilience.', 'display_order': 1})
        cat_capital, _ = Category.objects.get_or_create(name='Capital Allocation', defaults={'description': 'M&A, carve-outs, and long-horizon compounding.', 'display_order': 2})
        cat_governance, _ = Category.objects.get_or_create(name='Governance & Leadership', defaults={'description': 'Board craft, founder succession, and executive accountability.', 'display_order': 3})

        tag_ma, _ = Tag.objects.get_or_create(name='M&A')
        tag_ops, _ = Tag.objects.get_or_create(name='Operations')
        tag_europe, _ = Tag.objects.get_or_create(name='European Industry')

        now = timezone.now()

        post1, _ = BlogPost.objects.update_or_create(
            slug='the-case-for-patient-industrial-capital',
            defaults={
                'title': 'The Case for Patient Industrial Capital',
                'excerpt': 'Why three-to-five-year financial engineering cycles fail complex manufacturing businesses—and what enduring ownership looks like instead.',
                'content': (
                    '<p>Over the past decade, mid-market industrial businesses across Europe have been treated '
                    'much like software assets: levered aggressively, optimised for quarterly EBITDA optics, '
                    'and prepared for rapid secondary exits. Yet precision manufacturing does not compound on '
                    'spreadsheet timelines.</p>'
                    '<h2>Where Short-Termism Breaks Down</h2>'
                    '<p>When capital expenditure on tooling, apprenticeship programmes, and preventative maintenance '
                    'is deferred to flatter near-term cash flow, the business silently consumes its own future. '
                    'By the time margin erosion becomes visible in audited accounts, customer trust has already weakened.</p>'
                    '<blockquote><p>Real operational compounding happens when engineering leaders are given a ten-year '
                    'horizon and held strictly accountable for unit economics every single month.</p></blockquote>'
                    '<h3>Three Principles of Enduring Stewardship</h3>'
                    '<ul>'
                    '<li><strong>Conservative leverage:</strong> Industrial cyclicality demands balance-sheet headroom.</li>'
                    '<li><strong>Shop-floor proximity:</strong> Governance works best when directors understand bottlenecks firsthand.</li>'
                    '<li><strong>Aligned incentives:</strong> Management equity should reward free cash flow conversion, not top-line vanity.</li>'
                    '</ul>'
                ),
                'featured_image': 'demo/blog-editorial-1.jpg',
                'featured_image_alt': 'Fountain pen, linen notebook, and architectural blueprints on travertine desk',
                'author': author,
                'category': cat_capital,
                'status': 'published',
                'is_featured': True,
                'published_at': now - timedelta(days=14),
                'is_demo_data': True,
            },
        )
        post1.tags.set([tag_ops, tag_europe])

        post2, _ = BlogPost.objects.update_or_create(
            slug='first-hundred-days-in-a-cross-border-carve-out',
            defaults={
                'title': 'The First Hundred Days in a Cross-Border Carve-Out',
                'excerpt': 'Lessons from separating multi-site European engineering divisions without losing commercial momentum or key technical talent.',
                'content': (
                    '<p>Carving an operating division out of a multinational parent is among the most demanding '
                    'exercises in industrial management. Shared IT, treasury, and procurement agreements create '
                    'invisible dependencies that surface only after closing.</p>'
                    '<h2>Stabilise Cash and Customer Delivery First</h2>'
                    '<p>Before redesigning organisational charts, a standalone leadership team must secure working-capital '
                    'visibility and guarantee uninterrupted delivery to top-twenty customers.</p>'
                    '<p>Clear daily cash reporting and weekly plant-level backlog reviews eliminate the fog that '
                    'typically accompanies Transition Services Agreements (TSAs).</p>'
                ),
                'featured_image': 'demo/venture-industrial.jpg',
                'featured_image_alt': 'European precision engineering plant at dusk',
                'author': author,
                'category': cat_strategy,
                'status': 'published',
                'is_featured': False,
                'published_at': now - timedelta(days=32),
                'is_demo_data': True,
            },
        )
        post2.tags.set([tag_ma, tag_ops])

        post3, _ = BlogPost.objects.update_or_create(
            slug='structuring-boards-for-second-generation-founders',
            defaults={
                'title': 'Structuring Boards for Second-Generation Founders',
                'excerpt': 'How family-owned industrial enterprises can introduce independent oversight without losing the speed and conviction that built them.',
                'content': (
                    '<p>Many founders hesitate to formalise a board of directors because they fear bureaucracy. '
                    'In practice, a small, well-chosen board of three to five experienced operators sharpens '
                    'decision-making and protects family harmony.</p>'
                    '<h2>Separating Ownership from Operating Accountability</h2>'
                    '<p>The clearest gift a founding generation can leave its successors is an unambiguous charter '
                    'defining where shareholder strategy ends and executive authority begins.</p>'
                ),
                'featured_image': 'demo/office-about.jpg',
                'featured_image_alt': 'Minimalist executive boardroom in warm afternoon light',
                'author': author,
                'category': cat_governance,
                'status': 'published',
                'is_featured': False,
                'published_at': now - timedelta(days=60),
                'is_demo_data': True,
            },
        )
        post3.tags.set([tag_europe])

        # Draft & Scheduled articles (must NOT appear on public API or sitemap)
        BlogPost.objects.update_or_create(
            slug='internal-draft-supply-chain-notes',
            defaults={
                'title': 'Internal Draft: Nearshoring Economics in 2027',
                'excerpt': 'Working draft analysing freight and tooling cost curves across Central Europe.',
                'content': '<p>Private draft notes — not for public release.</p>',
                'author': author,
                'category': cat_strategy,
                'status': 'draft',
                'is_featured': False,
                'is_demo_data': True,
            },
        )

        BlogPost.objects.update_or_create(
            slug='scheduled-future-outlook-essay',
            defaults={
                'title': 'Scheduled Essay: European Grid Capex Outlook',
                'excerpt': 'Scheduled future publication examining transformer and cabling bottlenecks.',
                'content': '<p>Scheduled for future publication.</p>',
                'author': author,
                'category': cat_capital,
                'status': 'scheduled',
                'published_at': now + timedelta(days=10),
                'is_featured': False,
                'is_demo_data': True,
            },
        )

        # 14. SEO Defaults
        GlobalSEO.get_solo()
        HomepageSEO.get_solo()
        BlogListingSEO.get_solo()

        self.stdout.write(self.style.SUCCESS('Demonstration data loaded successfully.'))
