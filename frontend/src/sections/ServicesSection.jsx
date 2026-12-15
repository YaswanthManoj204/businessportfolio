import { useState } from 'react'
import { ArrowRight } from 'lucide-react'
import EditorialImage from '../components/EditorialImage'

export default function ServicesSection({ services = [], onSelectServiceForEnquiry }) {
  const [activeIndex, setActiveIndex] = useState(0)

  if (!services.length) return null
  const activeService = services[activeIndex] || services[0]

  const handleDiscuss = (serviceTitle) => {
    if (onSelectServiceForEnquiry) {
      onSelectServiceForEnquiry(serviceTitle)
    }
    document.getElementById('contact')?.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }

  return (
    <section id="expertise" className="border-b border-[var(--border-light)] bg-[var(--bg-secondary)]">
      <div className="mx-auto max-w-[1380px] px-6 py-20 md:px-10 md:py-28 lg:px-14">
        <div className="mb-14 flex flex-col gap-4 md:flex-row md:items-end md:justify-between border-b border-[var(--border-light)] pb-8">
          <div>
            <p className="eyebrow-label text-[var(--accent-hover)] mb-3">02 &mdash; Areas of Expertise</p>
            <h2 className="section-title text-[var(--ink-primary)]">
              Advisory &amp; Operating Mandates
            </h2>
          </div>
          <p className="max-w-md text-sm leading-relaxed text-[var(--ink-secondary)]">
            Focused engagements where direct operational experience and disciplined capital allocation create durable value.
          </p>
        </div>

        <div className="grid grid-cols-1 gap-12 lg:grid-cols-12 lg:gap-14">
          {/* Interactive Numbered Editorial Index */}
          <div className="lg:col-span-6 divide-y divide-[var(--border-light)] border-t border-b border-[var(--border-light)]">
            {services.map((service, idx) => {
              const isSelected = idx === activeIndex
              return (
                <button
                  key={service.id}
                  type="button"
                  onClick={() => setActiveIndex(idx)}
                  className={`w-full text-left py-6 px-2 transition-colors cursor-pointer group ${
                    isSelected ? 'bg-[var(--bg-primary)]/60' : 'hover:bg-[var(--bg-primary)]/30'
                  }`}
                >
                  <div className="flex items-start gap-5">
                    <span
                      className={`font-display text-2xl tabular-nums transition-colors ${
                        isSelected ? 'text-[var(--accent-hover)]' : 'text-[var(--ink-muted)]'
                      }`}
                    >
                      {service.number_label}
                    </span>
                    <div className="flex-1">
                      <h3 className="font-display text-2xl md:text-[1.65rem] font-medium text-[var(--ink-primary)] leading-snug">
                        {service.title}
                      </h3>
                      <p className="mt-2 text-sm leading-relaxed text-[var(--ink-secondary)]">
                        {service.short_summary}
                      </p>
                    </div>
                  </div>
                </button>
              )
            })}
          </div>

          {/* Active Mandate Detail Panel */}
          <div className="lg:col-span-6">
            <div className="bg-[var(--bg-primary)] border border-[var(--border-light)] p-6 md:p-8">
              {activeService.image && (
                <EditorialImage
                  src={activeService.image}
                  alt={activeService.image_alt || activeService.title}
                  aspectClass="aspect-[16/10]"
                  className="mb-7"
                />
              )}
              <p className="eyebrow-label text-[var(--accent-hover)] mb-3">
                Mandate {activeService.number_label}
              </p>
              <h3 className="font-display text-3xl font-medium text-[var(--ink-primary)] mb-4">
                {activeService.title}
              </h3>
              <p className="text-base leading-relaxed text-[var(--ink-secondary)] mb-8">
                {activeService.description}
              </p>
              <button
                type="button"
                onClick={() => handleDiscuss(activeService.title)}
                className="inline-flex items-center gap-2.5 border-b border-[var(--ink-primary)] pb-1 text-xs uppercase tracking-[0.16em] text-[var(--ink-primary)] transition-colors hover:border-[var(--accent)] hover:text-[var(--accent-hover)] cursor-pointer"
              >
                <span>{activeService.enquiry_cta_text || 'Discuss This Mandate'}</span>
                <ArrowRight className="h-3.5 w-3.5" />
              </button>
            </div>
          </div>
        </div>
      </div>
    </section>
  )
}
