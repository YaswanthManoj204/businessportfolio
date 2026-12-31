import { motion } from 'motion/react'
import { ArrowUpRight } from 'lucide-react'
import { fadeUpVariant, viewportConfig } from '../animations/motionPresets'
import EditorialImage from '../components/EditorialImage'

export default function VenturesSection({ ventures = [] }) {
  if (!ventures.length) return null

  return (
    <section id="ventures" className="border-b border-[var(--border-light)] bg-[var(--bg-primary)]">
      <div className="mx-auto max-w-[1380px] px-6 py-20 md:px-10 md:py-28 lg:px-14">
        <div className="mb-16 border-b border-[var(--border-light)] pb-8">
          <p className="eyebrow-label text-[var(--accent-hover)] mb-3">03 &mdash; Business Ventures</p>
          <h2 className="section-title text-[var(--ink-primary)]">
            Operating Platforms &amp; Directorships
          </h2>
        </div>

        <div className="space-y-20 md:space-y-24">
          {ventures.map((venture, idx) => {
            const reversed = idx % 2 === 1
            const hasImage = Boolean(venture.cover_image)
            return (
              <motion.article
                key={venture.id}
                initial="hidden"
                whileInView="visible"
                viewport={viewportConfig}
                variants={fadeUpVariant}
                className="grid grid-cols-1 items-center gap-10 lg:grid-cols-12 lg:gap-14"
              >
                {hasImage && (
                  <div className={`lg:col-span-7 ${reversed ? 'lg:order-2' : ''}`}>
                    <EditorialImage
                      src={venture.cover_image}
                      alt={venture.cover_image_alt || venture.name}
                      aspectClass="aspect-[16/10]"
                    />
                  </div>
                )}

                <div className={hasImage ? `lg:col-span-5 ${reversed ? 'lg:order-1' : ''}` : 'lg:col-span-8'}>
                  <div className="flex items-center gap-4 text-xs uppercase tracking-[0.14em] text-[var(--ink-muted)] mb-4">
                    <span>{venture.industry}</span>
                    {venture.founded_year && (
                      <>
                        <span>&middot;</span>
                        <span className="tabular-nums">Est. {venture.founded_year}</span>
                      </>
                    )}
                  </div>

                  <h3 className="font-display text-3xl md:text-4xl font-medium text-[var(--ink-primary)] mb-3">
                    {venture.name}
                  </h3>

                  <p className="text-sm font-medium text-[var(--accent-hover)] mb-5">
                    {venture.role}
                  </p>

                  <p className="text-base leading-relaxed text-[var(--ink-secondary)] mb-7">
                    {venture.description}
                  </p>

                  {venture.website_url && (
                    <a
                      href={venture.website_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-2 border-b border-[var(--ink-primary)] pb-1 text-xs uppercase tracking-[0.16em] text-[var(--ink-primary)] transition-colors hover:border-[var(--accent)] hover:text-[var(--accent-hover)]"
                    >
                      <span>Visit Venture</span>
                      <ArrowUpRight className="h-3.5 w-3.5" />
                    </a>
                  )}
                </div>
              </motion.article>
            )
          })}
        </div>
      </div>
    </section>
  )
}
