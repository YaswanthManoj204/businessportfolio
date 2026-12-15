import { motion } from 'motion/react'
import { ArrowRight } from 'lucide-react'
import { fadeUpVariant, imageRevealVariant } from '../animations/motionPresets'

export default function HeroSection({ profile }) {
  if (!profile) return null

  const scrollTo = (id) => {
    document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }

  return (
    <section
      id="home"
      className="relative border-b border-[var(--border-light)] bg-[var(--bg-primary)]"
    >
      <div className="mx-auto max-w-[1380px] px-6 pt-8 pb-16 md:px-10 md:pt-12 md:pb-20 lg:px-14 lg:pt-12 lg:pb-20">
        <div className="grid grid-cols-1 items-stretch gap-10 lg:grid-cols-12 lg:gap-14">
          {/* Left Editorial Column */}
          <div className="lg:col-span-8 flex flex-col justify-between gap-8 lg:py-1">
            {/* Top Editorial Masthead Strip */}
            <motion.div
              initial="hidden"
              animate="visible"
              custom={0}
              variants={fadeUpVariant}
              className="hidden lg:flex items-center justify-between border-t border-[var(--border-light)] pt-4 text-xs uppercase tracking-[0.14em] text-[var(--ink-secondary)]"
            >
              <span>{profile.full_name} &middot; {profile.location}</span>
              <span className="tabular-nums">{profile.years_of_experience} Years Experience</span>
            </motion.div>

            {/* Center Headline & Intro */}
            <div>
              <motion.p
                initial="hidden"
                animate="visible"
                custom={0.04}
                variants={fadeUpVariant}
                className="eyebrow-label text-[var(--accent-hover)] mb-5"
              >
                {profile.designation} &mdash; {profile.company_name}
              </motion.p>

              <motion.h1
                initial="hidden"
                animate="visible"
                custom={0.1}
                variants={fadeUpVariant}
                className="hero-title text-[var(--ink-primary)]"
              >
                {profile.hero_headline}
              </motion.h1>

              <motion.p
                initial="hidden"
                animate="visible"
                custom={0.16}
                variants={fadeUpVariant}
                className="mt-7 max-w-xl text-base md:text-lg leading-relaxed text-[var(--ink-secondary)]"
              >
                {profile.hero_subheadline}
              </motion.p>
            </div>

            {/* Bottom CTAs */}
            <motion.div
              initial="hidden"
              animate="visible"
              custom={0.22}
              variants={fadeUpVariant}
              className="flex flex-wrap items-center gap-6 border-t border-[var(--border-light)] pt-7"
            >
              <button
                type="button"
                onClick={() => scrollTo('contact')}
                className="inline-flex items-center gap-3 border border-[var(--ink-primary)] bg-[var(--ink-primary)] px-7 py-3.5 text-xs uppercase tracking-[0.16em] text-[var(--bg-primary)] transition-colors hover:bg-[var(--accent)] hover:border-[var(--accent)] cursor-pointer"
              >
                <span>{profile.hero_cta_primary_text || 'Arrange a Conversation'}</span>
                <ArrowRight className="h-3.5 w-3.5" />
              </button>

              {profile.hero_cta_secondary_text && (
                <button
                  type="button"
                  onClick={() => scrollTo('ventures')}
                  className="inline-flex items-center gap-2 border-b border-[var(--ink-primary)] pb-1 text-xs uppercase tracking-[0.16em] text-[var(--ink-primary)] transition-colors hover:border-[var(--accent)] hover:text-[var(--accent-hover)] cursor-pointer"
                >
                  <span>{profile.hero_cta_secondary_text}</span>
                </button>
              )}
            </motion.div>
          </div>

          {/* Right Portrait Column */}
          <div className="lg:col-span-4 flex lg:justify-end">
            <motion.figure
              initial="hidden"
              animate="visible"
              variants={imageRevealVariant}
              className="relative w-full max-w-[360px]"
            >
              <div className="aspect-[4/5] w-full overflow-hidden bg-[var(--bg-secondary)]">
                {profile.hero_portrait && (
                  <img
                    src={profile.hero_portrait}
                    alt={profile.hero_portrait_alt || profile.full_name}
                    loading="eager"
                    decoding="sync"
                    className="h-full w-full object-cover object-top"
                  />
                )}
              </div>
              <figcaption className="mt-3 flex items-center justify-between border-t border-[var(--border-light)] pt-3 text-xs text-[var(--ink-secondary)]">
                <span>{profile.full_name}</span>
                <span className="tabular-nums">
                  {profile.location} &middot; {profile.years_of_experience} Years
                </span>
              </figcaption>
            </motion.figure>
          </div>
        </div>
      </div>
    </section>
  )
}
