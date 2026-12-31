import { useState } from 'react'
import { ArrowLeft, ArrowRight, ArrowUpRight } from 'lucide-react'
import EditorialImage from '../components/EditorialImage'

export function AchievementsSection({ achievements = [] }) {
  if (!achievements.length) return null

  return (
    <section id="achievements" className="border-b border-[var(--border-light)] bg-[var(--bg-primary)]">
      <div className="mx-auto max-w-[1380px] px-6 py-20 md:px-10 md:py-24 lg:px-14">
        <div className="mb-12 border-b border-[var(--border-light)] pb-6">
          <p className="eyebrow-label text-[var(--accent-hover)] mb-3">Recognition</p>
          <h2 className="section-title text-[var(--ink-primary)]">Selected Honors &amp; Fellowships</h2>
        </div>

        <div className="grid grid-cols-1 gap-10 md:grid-cols-2">
          {achievements.map((item) => (
            <article key={item.id} className="border-t border-[var(--border-light)] pt-6">
              {item.image && (
                <div className="mb-5 overflow-hidden border border-[var(--border-light)] bg-[var(--bg-secondary)]">
                  <EditorialImage
                    src={item.image}
                    alt={item.image_alt || item.title}
                    aspectClass="aspect-[16/10]"
                    className="w-full"
                  />
                </div>
              )}
              <div className="flex items-baseline justify-between gap-4 mb-2">
                <span className="eyebrow-label text-[var(--ink-muted)]">{item.awarding_organisation}</span>
                <span className="font-display text-xl tabular-nums text-[var(--accent-hover)]">{item.year}</span>
              </div>
              <h3 className="font-display text-2xl font-medium text-[var(--ink-primary)] mb-3">
                {item.title}
              </h3>
              {item.description && (
                <p className="text-sm leading-relaxed text-[var(--ink-secondary)] mb-4">
                  {item.description}
                </p>
              )}
              {item.reference_url && (
                <a
                  href={item.reference_url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-1.5 text-xs uppercase tracking-[0.14em] text-[var(--ink-primary)] hover:text-[var(--accent-hover)]"
                >
                  <span>Reference</span>
                  <ArrowUpRight className="h-3.5 w-3.5" />
                </a>
              )}
            </article>
          ))}
        </div>
      </div>
    </section>
  )
}

export function ProjectsSection({ projects = [] }) {
  if (!projects.length) return null

  return (
    <section id="projects" className="border-b border-[var(--border-light)] bg-[var(--bg-primary)]">
      <div className="mx-auto max-w-[1380px] px-6 py-20 md:px-10 md:py-28 lg:px-14">
        <div className="mb-14 border-b border-[var(--border-light)] pb-6">
          <p className="eyebrow-label text-[var(--accent-hover)] mb-3">Selected Mandates</p>
          <h2 className="section-title text-[var(--ink-primary)]">Notable Case Studies</h2>
        </div>

        <div className="grid grid-cols-1 gap-14 lg:grid-cols-2">
          {projects.map((project) => (
            <article key={project.id} className="group">
              {project.cover_image && (
                <EditorialImage
                  src={project.cover_image}
                  alt={project.cover_image_alt || project.title}
                  aspectClass="aspect-[16/10]"
                  className="mb-6"
                />
              )}
              <div className="flex items-center justify-between text-xs uppercase tracking-[0.14em] text-[var(--ink-muted)] mb-2">
                <span>{project.category}</span>
                <span className="tabular-nums">{project.year}</span>
              </div>
              <h3 className="font-display text-3xl font-medium text-[var(--ink-primary)] mb-2">
                {project.title}
              </h3>
              <p className="text-xs uppercase tracking-[0.12em] text-[var(--accent-hover)] mb-4">
                {project.client_or_organisation}
              </p>
              <p className="text-sm leading-relaxed text-[var(--ink-secondary)]">
                {project.description}
              </p>
              {project.external_url && (
                <a
                  href={project.external_url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="mt-5 inline-flex items-center gap-1.5 border-b border-[var(--ink-primary)] pb-0.5 text-xs uppercase tracking-[0.14em] text-[var(--ink-primary)] hover:border-[var(--accent)] hover:text-[var(--accent-hover)]"
                >
                  <span>View Brief</span>
                  <ArrowUpRight className="h-3.5 w-3.5" />
                </a>
              )}
            </article>
          ))}
        </div>
      </div>
    </section>
  )
}

export function TestimonialsSection({ testimonials = [] }) {
  const [index, setIndex] = useState(0)
  if (!testimonials.length) return null

  const current = testimonials[index] || testimonials[0]
  const prev = () => setIndex((i) => (i === 0 ? testimonials.length - 1 : i - 1))
  const next = () => setIndex((i) => (i === testimonials.length - 1 ? 0 : i + 1))

  return (
    <section id="testimonials" className="border-b border-[var(--border-light)] bg-[var(--bg-secondary)]">
      <div className="mx-auto max-w-[1380px] px-6 py-20 md:px-10 md:py-28 lg:px-14">
        <div className="grid grid-cols-1 gap-10 lg:grid-cols-12">
          <div className="lg:col-span-4">
            <p className="eyebrow-label text-[var(--accent-hover)] mb-3">Client Perspectives</p>
            <h2 className="section-title text-[var(--ink-primary)]">Words from Partners</h2>
            {testimonials.length > 1 && (
              <div className="mt-8 flex items-center gap-4">
                <button
                  type="button"
                  onClick={prev}
                  aria-label="Previous testimonial"
                  className="p-2.5 border border-[var(--border-light)] bg-[var(--bg-primary)] text-[var(--ink-primary)] hover:border-[var(--ink-primary)] transition-colors cursor-pointer"
                >
                  <ArrowLeft className="h-4 w-4" />
                </button>
                <span className="text-xs tabular-nums text-[var(--ink-secondary)]">
                  0{index + 1} / 0{testimonials.length}
                </span>
                <button
                  type="button"
                  onClick={next}
                  aria-label="Next testimonial"
                  className="p-2.5 border border-[var(--border-light)] bg-[var(--bg-primary)] text-[var(--ink-primary)] hover:border-[var(--ink-primary)] transition-colors cursor-pointer"
                >
                  <ArrowRight className="h-4 w-4" />
                </button>
              </div>
            )}
          </div>

          <div className="lg:col-span-8">
            <blockquote className="font-display text-2xl md:text-4xl leading-[1.32] text-[var(--ink-primary)]">
              &ldquo;{current.quote}&rdquo;
            </blockquote>
            <div className="mt-8 border-t border-[var(--border-light)] pt-5">
              <p className="font-medium text-sm text-[var(--ink-primary)]">{current.client_name}</p>
              <p className="text-xs text-[var(--ink-secondary)] mt-0.5">
                {current.designation}, {current.company_name}
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>
  )
}

export function MediaCoverageSection({ items = [] }) {
  if (!items.length) return null

  return (
    <section id="media" className="border-b border-[var(--border-light)] bg-[var(--bg-primary)]">
      <div className="mx-auto max-w-[1380px] px-6 py-20 md:px-10 md:py-24 lg:px-14">
        <div className="mb-12 border-b border-[var(--border-light)] pb-6">
          <p className="eyebrow-label text-[var(--accent-hover)] mb-3">Press &amp; Speaking</p>
          <h2 className="section-title text-[var(--ink-primary)]">Media Coverage &amp; Interviews</h2>
        </div>

        <div className="divide-y divide-[var(--border-light)] border-b border-[var(--border-light)]">
          {items.map((item) => (
            <article key={item.id} className="grid grid-cols-1 gap-4 py-7 md:grid-cols-12 md:items-center">
              <div className="md:col-span-3">
                <p className="eyebrow-label text-[var(--ink-muted)]">{item.publication_name}</p>
                <p className="text-xs tabular-nums text-[var(--ink-secondary)] mt-1">{item.published_date}</p>
              </div>
              <div className="md:col-span-7">
                <h3 className="font-display text-2xl font-medium text-[var(--ink-primary)]">
                  {item.title}
                </h3>
                {item.summary && (
                  <p className="mt-1.5 text-sm text-[var(--ink-secondary)]">{item.summary}</p>
                )}
              </div>
              <div className="md:col-span-2 md:text-right">
                {item.external_url && (
                  <a
                    href={item.external_url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-1.5 text-xs uppercase tracking-[0.14em] text-[var(--ink-primary)] hover:text-[var(--accent-hover)]"
                  >
                    <span>Read</span>
                    <ArrowUpRight className="h-3.5 w-3.5" />
                  </a>
                )}
              </div>
            </article>
          ))}
        </div>
      </div>
    </section>
  )
}

export function OrganisationsSection({ organisations = [] }) {
  if (!organisations.length) return null

  return (
    <section id="organisations" className="border-b border-[var(--border-light)] bg-[var(--bg-primary)]">
      <div className="mx-auto max-w-[1380px] px-6 py-14 md:px-10 lg:px-14">
        <p className="eyebrow-label text-[var(--ink-muted)] mb-8">
          Affiliations &amp; Institutional Memberships
        </p>
        <div className="grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-3">
          {organisations.map((org) => (
            <div key={org.id} className="border-l border-[var(--border-light)] pl-5">
              <p className="font-display text-xl font-medium text-[var(--ink-primary)]">{org.name}</p>
              <p className="mt-1 text-xs uppercase tracking-[0.12em] text-[var(--ink-secondary)]">
                {org.relationship_role}
              </p>
            </div>
          ))}
        </div>
      </div>
    </section>
  )
}
