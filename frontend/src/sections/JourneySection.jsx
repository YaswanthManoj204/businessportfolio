import { motion } from 'motion/react'
import { fadeUpVariant, viewportConfig } from '../animations/motionPresets'

export default function JourneySection({ journey = [] }) {
  if (!journey.length) return null

  return (
    <section id="journey" className="border-b border-[var(--border-light)] bg-[var(--bg-secondary)]">
      <div className="mx-auto max-w-[1380px] px-6 py-20 md:px-10 md:py-28 lg:px-14">
        <div className="mb-14 grid grid-cols-1 gap-6 lg:grid-cols-12">
          <div className="lg:col-span-5">
            <p className="eyebrow-label text-[var(--accent-hover)] mb-3">04 &mdash; Chronology</p>
            <h2 className="section-title text-[var(--ink-primary)]">
              Professional Journey
            </h2>
          </div>
          <div className="lg:col-span-7 lg:flex lg:items-end">
            <p className="max-w-xl text-sm leading-relaxed text-[var(--ink-secondary)]">
              Two decades of progressive operating responsibility across European engineering, corporate restructuring, and principal investing.
            </p>
          </div>
        </div>

        <div className="border-t border-[var(--border-light)] divide-y divide-[var(--border-light)]">
          {journey.map((item, idx) => (
            <motion.div
              key={item.id}
              initial="hidden"
              whileInView="visible"
              viewport={viewportConfig}
              custom={idx * 0.04}
              variants={fadeUpVariant}
              className="grid grid-cols-1 gap-4 py-8 md:grid-cols-12 md:gap-8 items-baseline"
            >
              <div className="md:col-span-3">
                <span className="font-display text-2xl tabular-nums text-[var(--accent-hover)]">
                  {item.year}
                </span>
              </div>

              <div className="md:col-span-4">
                <h3 className="font-display text-2xl font-medium text-[var(--ink-primary)]">
                  {item.title}
                </h3>
                <p className="mt-1 text-sm text-[var(--ink-secondary)]">
                  {item.organisation}
                  {item.location ? ` · ${item.location}` : ''}
                </p>
              </div>

              <div className="md:col-span-5">
                <p className="text-sm leading-relaxed text-[var(--ink-secondary)]">
                  {item.description}
                </p>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  )
}
