import { useEffect, useState } from 'react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import { Menu, X } from 'lucide-react'

export default function Navbar({ siteName = 'Julian Mercer', navItems = [], ctaText = 'Inquire' }) {
  const [scrolled, setScrolled] = useState(false)
  const [mobileOpen, setMobileOpen] = useState(false)
  const [activeId, setActiveId] = useState('home')
  const location = useLocation()
  const navigate = useNavigate()
  const isHome = location.pathname === '/'

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 28)
    window.addEventListener('scroll', onScroll, { passive: true })
    return () => window.removeEventListener('scroll', onScroll)
  }, [])

  useEffect(() => {
    if (!isHome) {
      setActiveId('')
      return
    }
    const ids = ['home', ...navItems.map((i) => i.id)]
    const elements = ids.map((id) => document.getElementById(id)).filter(Boolean)
    if (!elements.length) return

    const observer = new IntersectionObserver(
      (entries) => {
        const visible = entries
          .filter((e) => e.isIntersecting)
          .sort((a, b) => b.intersectionRatio - a.intersectionRatio)
        if (visible.length > 0) {
          setActiveId(visible[0].target.id)
        }
      },
      { rootMargin: '-30% 0px -55% 0px', threshold: [0.1, 0.4] }
    )
    elements.forEach((el) => observer.observe(el))
    return () => observer.disconnect()
  }, [isHome, navItems])

  const handleSectionClick = (e, sectionId) => {
    e.preventDefault()
    setMobileOpen(false)
    if (isHome) {
      const target = document.getElementById(sectionId)
      if (target) {
        target.scrollIntoView({ behavior: 'smooth', block: 'start' })
      }
    } else {
      navigate(`/#${sectionId}`)
    }
  }

  return (
    <header
      className={`sticky top-0 z-50 transition-colors duration-300 ${
        scrolled
          ? 'bg-[var(--bg-primary)]/95 backdrop-blur-sm border-b border-[var(--border-light)]'
          : 'bg-[var(--bg-primary)] border-b border-transparent'
      }`}
    >
      <nav
        aria-label="Primary Navigation"
        className="mx-auto flex max-w-[1380px] items-center justify-between px-6 py-4 md:px-10 lg:px-14"
      >
        <Link
          to="/"
          onClick={(e) => {
            if (isHome) handleSectionClick(e, 'home')
          }}
          className="font-display text-xl md:text-2xl font-medium tracking-[-0.01em] text-[var(--ink-primary)] whitespace-nowrap"
        >
          {siteName}
        </Link>

        {/* Desktop Links */}
        <ul className="hidden lg:flex items-center gap-7">
          <li>
            <a
              href="/#home"
              onClick={(e) => handleSectionClick(e, 'home')}
              className={`eyebrow-label py-1 transition-colors border-b ${
                isHome && activeId === 'home'
                  ? 'text-[var(--ink-primary)] border-[var(--accent)]'
                  : 'text-[var(--ink-secondary)] border-transparent hover:text-[var(--ink-primary)]'
              }`}
            >
              Home
            </a>
          </li>
          {navItems.map((item) => (
            <li key={item.id}>
              <a
                href={`/#${item.id}`}
                onClick={(e) => handleSectionClick(e, item.id)}
                className={`eyebrow-label py-1 transition-colors border-b ${
                  isHome && activeId === item.id
                    ? 'text-[var(--ink-primary)] border-[var(--accent)]'
                    : 'text-[var(--ink-secondary)] border-transparent hover:text-[var(--ink-primary)]'
                }`}
              >
                {item.label}
              </a>
            </li>
          ))}
        </ul>

        <div className="hidden lg:flex items-center gap-6">
          <a
            href="/#contact"
            onClick={(e) => handleSectionClick(e, 'contact')}
            className="inline-flex items-center border border-[var(--ink-primary)] bg-[var(--ink-primary)] px-5 py-2.5 text-xs uppercase tracking-[0.14em] text-[var(--bg-primary)] transition-colors hover:bg-[var(--accent)] hover:border-[var(--accent)]"
          >
            {ctaText}
          </a>
        </div>

        {/* Mobile Toggle */}
        <button
          type="button"
          onClick={() => setMobileOpen((prev) => !prev)}
          aria-expanded={mobileOpen}
          aria-controls="mobile-navigation-drawer"
          aria-label={mobileOpen ? 'Close menu' : 'Open menu'}
          className="lg:hidden inline-flex items-center justify-center p-2 text-[var(--ink-primary)] border border-[var(--border-light)]"
        >
          {mobileOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
        </button>
      </nav>

      {/* Mobile Drawer */}
      {mobileOpen && (
        <div
          id="mobile-navigation-drawer"
          className="lg:hidden border-t border-[var(--border-light)] bg-[var(--bg-primary)] px-6 py-8"
        >
          <ul className="flex flex-col gap-5">
            <li>
              <a
                href="/#home"
                onClick={(e) => handleSectionClick(e, 'home')}
                className="font-display text-2xl text-[var(--ink-primary)] block"
              >
                Home
              </a>
            </li>
            {navItems.map((item) => (
              <li key={item.id}>
                <a
                  href={`/#${item.id}`}
                  onClick={(e) => handleSectionClick(e, item.id)}
                  className="font-display text-2xl text-[var(--ink-primary)] block"
                >
                  {item.label}
                </a>
              </li>
            ))}
            <li className="pt-2 border-t border-[var(--border-light)]">
              <Link
                to="/blogs"
                onClick={() => setMobileOpen(false)}
                className="font-display text-2xl text-[var(--accent-hover)] block"
              >
                Journal / Blog
              </Link>
            </li>
            <li className="pt-2">
              <a
                href="/#contact"
                onClick={(e) => handleSectionClick(e, 'contact')}
                className="inline-flex w-full justify-center border border-[var(--ink-primary)] bg-[var(--ink-primary)] px-5 py-3 text-xs uppercase tracking-[0.16em] text-[var(--bg-primary)]"
              >
                {ctaText}
              </a>
            </li>
          </ul>
        </div>
      )}
    </header>
  )
}
