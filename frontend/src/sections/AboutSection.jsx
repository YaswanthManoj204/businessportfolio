import { motion } from 'motion/react'
import { fadeUpVariant, viewportConfig } from '../animations/motionPresets'
import EditorialImage from '../components/EditorialImage'

export default function AboutSection({ profile }) {
  if (!profile) return null

  const paragraphs = (profile.biography || '').split(/\n\s*\n/).filter(Boolean)

  return (
    <section id="about" className="border-b border-[var(--border-light)] bg-[var(--bg-primary)]">
      <div className="mx-auto max-w-[1380px] px-6 py-20 md:px-10 md:py-28 lg:px-14">
        <div className="grid grid-cols-1 gap-12 lg:grid-cols-12 lg:gap-16">
          {/* Left Sticky Column */}
          <div className="lg:col-span-5">
            <div className="lg:sticky lg:top-28">
              <p className="eyebrow-label text-[var(--accent-hover)] mb-4">01 &mdash; Perspective &amp; Background</p>
              <h2 className="section-title text-[var(--ink-primary)] mb-8">
                {profile.about_heading}
              </h2>
              {profile.about_image && (
                <EditorialImage
                  src={profile.about_image}
                  alt={profile.about_image_alt || 'Advisory office interior'}
                  aspectClass="aspect-[4/3]"
                />
              )}
            </div>
          </div>

          {/* Right Narrative Column */}
          <motion.div
            initial="hidden"
            whileInView="visible"
            viewport={viewportConfig}
            variants={fadeUpVariant}
            className="lg:col-span-7 lg:pt-8"
          >
            <blockquote className="editorial-lead border-l-2 border-[var(--accent)] pl-6 text-[var(--ink-primary)] mb-10">
              {profile.about_lead}
            </blockquote>

            <div className="space-y-6 text-base md:text-[1.0625rem] leading-[1.78] text-[var(--ink-secondary)]">
              {paragraphs.map((para, idx) => (
                <p key={idx}>{para}</p>
              ))}
            </div>

            {(profile.personal_philosophy || profile.business_approach) && (
              <div className="mt-12 grid grid-cols-1 gap-8 border-t border-[var(--border-light)] pt-10 sm:grid-cols-2">
                {profile.personal_philosophy && (
                  <div>
                    <h3 className="eyebrow-label text-[var(--ink-primary)] mb-3">
                      Operating Philosophy
                    </h3>
                    <p className="text-sm leading-relaxed text-[var(--ink-secondary)]">
                      {profile.personal_philosophy}
                    </p>
                  </div>
                )}
                {profile.business_approach && (
                  <div>
                    <h3 className="eyebrow-label text-[var(--ink-primary)] mb-3">
                      Partnership Approach
                    </h3>
                    <p className="text-sm leading-relaxed text-[var(--ink-secondary)]">
                      {profile.business_approach}
                    </p>
                  </div>
                )}
              </div>
            )}
          </motion.div>
        </div>
      </div>
    </section>
  )
}
