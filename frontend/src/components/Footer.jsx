import { Link, useLocation, useNavigate } from 'react-router-dom'
import { ArrowUpRight } from 'lucide-react'

export default function Footer({
  siteSettings = {},
  profile = {},
  socialLinks = [],
  navItems = [],
}) {
  const year = new Date().getFullYear()
  const location = useLocation()
  const navigate = useNavigate()
  const isHome = location.pathname === '/'

  const handleSectionLink = (e, id) => {
    e.preventDefault()
    if (isHome) {
      document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' })
    } else {
      navigate(`/#${id}`)
    }
  }

  return (
    <footer className="bg-[var(--bg-dark)] text-[#F6F3EE] border-t border-[var(--border-dark)]">
      <div className="mx-auto max-w-[1380px] px-6 py-16 md:px-10 lg:px-14 lg:py-20">
        <div className="grid grid-cols-1 gap-12 lg:grid-cols-12 lg:gap-10 pb-14 border-b border-[var(--border-dark)]">
          {/* Identity */}
          <div className="lg:col-span-5">
            <Link to="/" className="font-display text-3xl font-medium tracking-[-0.01em] text-[#F6F3EE]">
              {siteSettings.site_name || profile.full_name || 'Julian Mercer'}
            </Link>
            <p className="mt-4 max-w-md text-sm leading-relaxed text-[#B8B2A8]">
              {siteSettings.tagline || profile.designation}
            </p>
            {siteSettings.footer_note && (
              <p className="mt-3 max-w-md text-xs leading-relaxed text-[#8A847C]">
                {siteSettings.footer_note}
              </p>
            )}
          </div>

          {/* Navigation & Mandatory Blog Link */}
          <div className="lg:col-span-3">
            <p className="eyebrow-label text-[#8A847C] mb-5">Navigation</p>
            <ul className="space-y-3 text-sm">
              {navItems.map((item) => (
                <li key={item.id}>
                  <a
                    href={`/#${item.id}`}
                    onClick={(e) => handleSectionLink(e, item.id)}
                    className="text-[#D8D3CA] transition-colors hover:text-[var(--accent)]"
                  >
                    {item.label}
                  </a>
                </li>
              ))}
              <li className="pt-2">
                <Link
                  to="/blogs"
                  className="inline-flex items-center gap-1.5 font-medium text-[#F6F3EE] underline decoration-[var(--accent)] underline-offset-4 transition-colors hover:text-[var(--accent)]"
                >
                  Blog &amp; Journal
                  <ArrowUpRight className="h-3.5 w-3.5" />
                </Link>
              </li>
            </ul>
          </div>

          {/* Direct Contact & Socials */}
          <div className="lg:col-span-4">
            <p className="eyebrow-label text-[#8A847C] mb-5">Office &amp; Correspondence</p>
            <div className="space-y-2.5 text-sm text-[#D8D3CA]">
              {profile.email && (
                <p>
                  {siteSettings.enable_live_contact_links ? (
                    <a href={`mailto:${profile.email}`} className="hover:text-[var(--accent)] transition-colors">
                      {profile.email}
                    </a>
                  ) : (
                    <span>{profile.email}</span>
                  )}
                </p>
              )}
              {profile.phone && (
                <p>
                  {siteSettings.enable_live_contact_links ? (
                    <a href={`tel:${profile.phone.replace(/\s+/g, '')}`} className="hover:text-[var(--accent)] transition-colors">
                      {profile.phone}
                    </a>
                  ) : (
                    <span>{profile.phone}</span>
                  )}
                </p>
              )}
              {profile.office_address && (
                <p className="text-xs leading-relaxed text-[#8A847C] pt-1">
                  {profile.office_address}
                </p>
              )}
            </div>

            {socialLinks.length > 0 && (
              <div className="mt-6 flex flex-wrap gap-5">
                {socialLinks.map((social) => (
                  <a
                    key={social.id}
                    href={social.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="eyebrow-label text-[#B8B2A8] hover:text-[var(--accent)] transition-colors"
                  >
                    {social.label}
                  </a>
                ))}
              </div>
            )}
          </div>
        </div>

        <div className="pt-8 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between text-xs text-[#8A847C]">
          <p>
            &copy; {year} {siteSettings.copyright_holder || profile.full_name || 'Julian Mercer'}. All rights reserved.
          </p>
          <p>
            {profile.location || 'London & Zurich'}
          </p>
        </div>
      </div>
    </footer>
  )
}
