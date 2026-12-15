import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { fetchSiteSettings } from '../services/api'
import { applyBrandingTokens } from '../utils/seo'
import Navbar from '../components/Navbar'
import Footer from '../components/Footer'

export default function NotFoundPage() {
  const [siteData, setSiteData] = useState(null)

  useEffect(() => {
    fetchSiteSettings()
      .then((site) => {
        setSiteData(site)
        applyBrandingTokens(site.branding)
      })
      .catch(() => null)
  }, [])

  const navItems = [
    { id: 'about', label: 'About' },
    { id: 'expertise', label: 'Expertise' },
    { id: 'ventures', label: 'Ventures' },
    { id: 'journey', label: 'Journey' },
    { id: 'contact', label: 'Contact' },
  ]

  return (
    <div className="min-h-screen flex flex-col bg-[var(--bg-primary)]">
      <Navbar siteName={siteData?.site?.site_name || 'Julian Mercer'} navItems={navItems} />
      <main className="flex-1 flex items-center justify-center px-6 py-24">
        <div className="max-w-xl text-center">
          <p className="eyebrow-label text-[var(--accent-hover)] mb-4">Error 404</p>
          <h1 className="hero-title text-[var(--ink-primary)] mb-5">Page Not Found</h1>
          <p className="text-base leading-relaxed text-[var(--ink-secondary)] mb-10">
            The page or article you requested is unavailable or has been moved.
          </p>
          <div className="flex flex-wrap items-center justify-center gap-6">
            <Link
              to="/"
              className="border border-[var(--ink-primary)] bg-[var(--ink-primary)] px-7 py-3 text-xs uppercase tracking-[0.16em] text-[var(--bg-primary)] hover:bg-[var(--accent)] hover:border-[var(--accent)] transition-colors"
            >
              Return Home
            </Link>
            <Link
              to="/blogs"
              className="border-b border-[var(--ink-primary)] pb-1 text-xs uppercase tracking-[0.16em] text-[var(--ink-primary)] hover:border-[var(--accent)] hover:text-[var(--accent-hover)]"
            >
              Visit Journal
            </Link>
          </div>
        </div>
      </main>
      <Footer
        siteSettings={siteData?.site}
        socialLinks={siteData?.social_links}
        navItems={navItems}
      />
    </div>
  )
}
