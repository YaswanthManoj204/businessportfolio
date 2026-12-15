import { useEffect, useMemo, useState } from 'react'
import { useLocation } from 'react-router-dom'
import { fetchHomepageData, fetchSeoSettings } from '../services/api'
import { applyBrandingTokens, applyDocumentSeo } from '../utils/seo'
import Navbar from '../components/Navbar'
import Footer from '../components/Footer'
import HeroSection from '../sections/HeroSection'
import AboutSection from '../sections/AboutSection'
import StatsSection from '../sections/StatsSection'
import ServicesSection from '../sections/ServicesSection'
import VenturesSection from '../sections/VenturesSection'
import JourneySection from '../sections/JourneySection'
import {
  AchievementsSection,
  ProjectsSection,
  TestimonialsSection,
  MediaCoverageSection,
  OrganisationsSection,
} from '../sections/OptionalSections'
import ContactSection from '../sections/ContactSection'

export default function HomePage() {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [enquirySubject, setEnquirySubject] = useState('')
  const location = useLocation()

  useEffect(() => {
    let active = true
    Promise.all([fetchHomepageData(), fetchSeoSettings().catch(() => null)])
      .then(([homepage, seo]) => {
        if (!active) return
        setData(homepage)
        applyBrandingTokens(homepage.branding)
        if (seo?.homepage) {
          applyDocumentSeo({
            title: seo.homepage.seo_title || seo.global?.site_title,
            description: seo.homepage.meta_description || seo.global?.default_meta_description,
            canonicalUrl: seo.homepage.canonical_url,
            ogTitle: seo.homepage.og_title,
            ogDescription: seo.homepage.og_description,
            ogImage: seo.homepage.og_image || seo.global?.default_og_image,
          })
        }
      })
      .catch((err) => {
        if (!active) return
        setError(err.message || 'Unable to load portfolio content.')
      })
      .finally(() => {
        if (active) setLoading(false)
      })
    return () => {
      active = false
    }
  }, [])

  useEffect(() => {
    if (!loading && location.hash) {
      const targetId = location.hash.replace('#', '')
      setTimeout(() => {
        document.getElementById(targetId)?.scrollIntoView({ behavior: 'smooth', block: 'start' })
      }, 80)
    }
  }, [loading, location.hash])

  const navItems = useMemo(() => {
    if (!data) return []
    const v = data.visibility || {}
    const items = []
    if (v.show_about) items.push({ id: 'about', label: 'About' })
    if (v.show_services && data.services?.length) items.push({ id: 'expertise', label: 'Expertise' })
    if (v.show_ventures && data.ventures?.length) items.push({ id: 'ventures', label: 'Ventures' })
    if (v.show_journey && data.journey?.length) items.push({ id: 'journey', label: 'Journey' })
    if (v.show_contact) items.push({ id: 'contact', label: 'Contact' })
    return items
  }, [data])

  if (loading) {
    return (
      <div className="min-h-screen bg-[var(--bg-primary)] flex items-center justify-center px-6">
        <p className="eyebrow-label text-[var(--ink-secondary)]">Loading Portfolio...</p>
      </div>
    )
  }

  if (error || !data) {
    return (
      <div className="min-h-screen bg-[var(--bg-primary)] flex flex-col items-center justify-center px-6 text-center">
        <p className="font-display text-3xl text-[var(--ink-primary)] mb-3">Unable to Load Content</p>
        <p className="text-sm text-[var(--ink-secondary)] mb-6">{error}</p>
        <button
          type="button"
          onClick={() => window.location.reload()}
          className="border border-[var(--ink-primary)] px-6 py-2.5 text-xs uppercase tracking-[0.14em] cursor-pointer"
        >
          Retry
        </button>
      </div>
    )
  }

  const v = data.visibility || {}

  return (
    <div className="min-h-screen flex flex-col bg-[var(--bg-primary)]">
      <Navbar
        siteName={data.site_settings?.site_name || data.profile?.full_name}
        navItems={navItems}
        ctaText={data.profile?.hero_cta_primary_text ? 'Inquire' : 'Contact'}
      />

      <main className="flex-1">
        <HeroSection profile={data.profile} />

        {v.show_about && <AboutSection profile={data.profile} />}

        {v.show_stats && data.statistics?.length > 0 && (
          <StatsSection statistics={data.statistics} />
        )}

        {v.show_services && data.services?.length > 0 && (
          <ServicesSection
            services={data.services}
            onSelectServiceForEnquiry={(title) => setEnquirySubject(`Inquiry: ${title}`)}
          />
        )}

        {v.show_ventures && data.ventures?.length > 0 && (
          <VenturesSection ventures={data.ventures} />
        )}

        {v.show_journey && data.journey?.length > 0 && (
          <JourneySection journey={data.journey} />
        )}

        {v.show_achievements && data.achievements?.length > 0 && (
          <AchievementsSection achievements={data.achievements} />
        )}

        {v.show_projects && data.projects?.length > 0 && (
          <ProjectsSection projects={data.projects} />
        )}

        {v.show_testimonials && data.testimonials?.length > 0 && (
          <TestimonialsSection testimonials={data.testimonials} />
        )}

        {v.show_media_coverage && data.media_coverage?.length > 0 && (
          <MediaCoverageSection items={data.media_coverage} />
        )}

        {v.show_organisations && data.organisations?.length > 0 && (
          <OrganisationsSection organisations={data.organisations} />
        )}

        {v.show_contact && (
          <ContactSection
            profile={data.profile}
            siteSettings={data.site_settings}
            socialLinks={data.social_links}
            prefilledSubject={enquirySubject}
          />
        )}
      </main>

      <Footer
        siteSettings={data.site_settings}
        profile={data.profile}
        socialLinks={data.social_links}
        navItems={navItems}
      />
    </div>
  )
}
