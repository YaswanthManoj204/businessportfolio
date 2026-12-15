import { useEffect, useState } from 'react'
import { ArrowRight, CheckCircle2, AlertCircle } from 'lucide-react'
import { submitContactEnquiry } from '../services/api'

export default function ContactSection({
  profile = {},
  siteSettings = {},
  socialLinks = [],
  prefilledSubject = '',
}) {
  const [form, setForm] = useState({
    full_name: '',
    email: '',
    phone: '',
    subject: '',
    message: '',
    website: '',
  })
  const [submitting, setSubmitting] = useState(false)
  const [status, setStatus] = useState(null) // { type: 'success' | 'error', text: string }
  const [fieldErrors, setFieldErrors] = useState({})

  useEffect(() => {
    if (prefilledSubject) {
      setForm((prev) => ({ ...prev, subject: prefilledSubject }))
    }
  }, [prefilledSubject])

  const handleChange = (e) => {
    const { name, value } = e.target
    setForm((prev) => ({ ...prev, [name]: value }))
    if (fieldErrors[name]) {
      setFieldErrors((prev) => ({ ...prev, [name]: undefined }))
    }
  }

  const validate = () => {
    const errors = {}
    if (form.full_name.trim().length < 2) errors.full_name = 'Please enter your full name.'
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email.trim())) errors.email = 'Please enter a valid email address.'
    if (form.subject.trim().length < 3) errors.subject = 'Please provide a brief subject.'
    if (form.message.trim().length < 10) errors.message = 'Please include a message of at least 10 characters.'
    setFieldErrors(errors)
    return Object.keys(errors).length === 0
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setStatus(null)
    if (!validate()) return

    setSubmitting(true)
    try {
      const res = await submitContactEnquiry(form)
      setStatus({
        type: 'success',
        text: res.detail || 'Thank you. Your enquiry has been received.',
      })
      setForm({ full_name: '', email: '', phone: '', subject: '', message: '', website: '' })
    } catch (err) {
      if (err.data && typeof err.data === 'object' && !err.data.detail) {
        const mapped = {}
        Object.entries(err.data).forEach(([k, v]) => {
          mapped[k] = Array.isArray(v) ? v[0] : String(v)
        })
        setFieldErrors(mapped)
        setStatus({ type: 'error', text: 'Please review the highlighted fields below.' })
      } else {
        setStatus({
          type: 'error',
          text: err.message || 'Unable to submit enquiry right now. Please try again shortly.',
        })
      }
    } finally {
      setSubmitting(false)
    }
  }

  const liveLinks = Boolean(siteSettings.enable_live_contact_links)

  return (
    <section id="contact" className="bg-[var(--bg-primary)]">
      <div className="mx-auto max-w-[1380px] px-6 py-20 md:px-10 md:py-28 lg:px-14">
        <div className="grid grid-cols-1 gap-14 lg:grid-cols-12 lg:gap-16">
          {/* Left Direct Correspondence */}
          <div className="lg:col-span-5">
            <p className="eyebrow-label text-[var(--accent-hover)] mb-3">05 &mdash; Correspondence</p>
            <h2 className="section-title text-[var(--ink-primary)] mb-5">
              {profile.contact_heading || 'Initiate a Private Discussion'}
            </h2>
            <p className="text-base leading-relaxed text-[var(--ink-secondary)] mb-10">
              {profile.contact_intro}
            </p>

            <dl className="divide-y divide-[var(--border-light)] border-t border-b border-[var(--border-light)] text-sm">
              {profile.email && (
                <div className="py-4 flex justify-between gap-4">
                  <dt className="eyebrow-label text-[var(--ink-muted)] pt-1">Email</dt>
                  <dd className="text-right text-[var(--ink-primary)]">
                    {liveLinks ? (
                      <a href={`mailto:${profile.email}`} className="hover:text-[var(--accent-hover)] underline underline-offset-4">
                        {profile.email}
                      </a>
                    ) : (
                      <span>{profile.email}</span>
                    )}
                  </dd>
                </div>
              )}

              {profile.phone && (
                <div className="py-4 flex justify-between gap-4">
                  <dt className="eyebrow-label text-[var(--ink-muted)] pt-1">Telephone</dt>
                  <dd className="text-right text-[var(--ink-primary)] tabular-nums">
                    {liveLinks ? (
                      <a href={`tel:${profile.phone.replace(/\s+/g, '')}`} className="hover:text-[var(--accent-hover)]">
                        {profile.phone}
                      </a>
                    ) : (
                      <span>{profile.phone}</span>
                    )}
                  </dd>
                </div>
              )}

              {profile.whatsapp_number && (
                <div className="py-4 flex justify-between gap-4">
                  <dt className="eyebrow-label text-[var(--ink-muted)] pt-1">WhatsApp</dt>
                  <dd className="text-right text-[var(--ink-primary)]">
                    {liveLinks ? (
                      <a
                        href={`https://wa.me/${profile.whatsapp_number.replace(/\D/g, '')}`}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="hover:text-[var(--accent-hover)] underline underline-offset-4"
                      >
                        Message Directly
                      </a>
                    ) : (
                      <span>+{profile.whatsapp_number} (Demo)</span>
                    )}
                  </dd>
                </div>
              )}

              {profile.office_address && (
                <div className="py-4 flex justify-between gap-6">
                  <dt className="eyebrow-label text-[var(--ink-muted)] pt-1 shrink-0">Office</dt>
                  <dd className="text-right text-[var(--ink-secondary)] leading-relaxed">
                    {profile.office_address}
                  </dd>
                </div>
              )}
            </dl>

            {socialLinks.length > 0 && (
              <div className="mt-8 flex flex-wrap gap-6">
                {socialLinks.map((social) => (
                  <a
                    key={social.id}
                    href={social.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="eyebrow-label text-[var(--ink-primary)] border-b border-transparent hover:border-[var(--accent)] hover:text-[var(--accent-hover)] pb-1 transition-colors"
                  >
                    {social.label}
                  </a>
                ))}
              </div>
            )}
          </div>

          {/* Right Architectural Enquiry Form */}
          <div className="lg:col-span-7">
            <form
              onSubmit={handleSubmit}
              noValidate
              className="bg-[var(--bg-secondary)] border border-[var(--border-light)] p-7 md:p-10"
            >
              {/* Honeypot */}
              <div className="hidden" aria-hidden="true">
                <label htmlFor="website">Website</label>
                <input
                  id="website"
                  name="website"
                  type="text"
                  tabIndex={-1}
                  autoComplete="off"
                  value={form.website}
                  onChange={handleChange}
                />
              </div>

              <div className="grid grid-cols-1 gap-7 sm:grid-cols-2">
                <div>
                  <label htmlFor="full_name" className="eyebrow-label text-[var(--ink-secondary)] block mb-2">
                    Full Name *
                  </label>
                  <input
                    id="full_name"
                    name="full_name"
                    type="text"
                    required
                    value={form.full_name}
                    onChange={handleChange}
                    placeholder="Eleanor Vance"
                    className="w-full border-b border-[var(--border-light)] bg-transparent py-2.5 text-sm text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)] focus:border-[var(--ink-primary)] focus:outline-none"
                  />
                  {fieldErrors.full_name && (
                    <p className="mt-1.5 text-xs text-[#9A3B3B]">{fieldErrors.full_name}</p>
                  )}
                </div>

                <div>
                  <label htmlFor="email" className="eyebrow-label text-[var(--ink-secondary)] block mb-2">
                    Email Address *
                  </label>
                  <input
                    id="email"
                    name="email"
                    type="email"
                    required
                    value={form.email}
                    onChange={handleChange}
                    placeholder="name@company.com"
                    className="w-full border-b border-[var(--border-light)] bg-transparent py-2.5 text-sm text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)] focus:border-[var(--ink-primary)] focus:outline-none"
                  />
                  {fieldErrors.email && (
                    <p className="mt-1.5 text-xs text-[#9A3B3B]">{fieldErrors.email}</p>
                  )}
                </div>

                <div>
                  <label htmlFor="phone" className="eyebrow-label text-[var(--ink-secondary)] block mb-2">
                    Phone Number
                  </label>
                  <input
                    id="phone"
                    name="phone"
                    type="tel"
                    value={form.phone}
                    onChange={handleChange}
                    placeholder="+44 20 7946 0000"
                    className="w-full border-b border-[var(--border-light)] bg-transparent py-2.5 text-sm text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)] focus:border-[var(--ink-primary)] focus:outline-none"
                  />
                </div>

                <div>
                  <label htmlFor="subject" className="eyebrow-label text-[var(--ink-secondary)] block mb-2">
                    Subject *
                  </label>
                  <input
                    id="subject"
                    name="subject"
                    type="text"
                    required
                    value={form.subject}
                    onChange={handleChange}
                    placeholder="Board Advisory / Co-Investment"
                    className="w-full border-b border-[var(--border-light)] bg-transparent py-2.5 text-sm text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)] focus:border-[var(--ink-primary)] focus:outline-none"
                  />
                  {fieldErrors.subject && (
                    <p className="mt-1.5 text-xs text-[#9A3B3B]">{fieldErrors.subject}</p>
                  )}
                </div>
              </div>

              <div className="mt-7">
                <label htmlFor="message" className="eyebrow-label text-[var(--ink-secondary)] block mb-2">
                  Message *
                </label>
                <textarea
                  id="message"
                  name="message"
                  rows={5}
                  required
                  value={form.message}
                  onChange={handleChange}
                  placeholder="Share brief context regarding your organisation, timeline, or mandate."
                  className="w-full border-b border-[var(--border-light)] bg-transparent py-2.5 text-sm text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)] focus:border-[var(--ink-primary)] focus:outline-none resize-y"
                />
                {fieldErrors.message && (
                  <p className="mt-1.5 text-xs text-[#9A3B3B]">{fieldErrors.message}</p>
                )}
              </div>

              {status && (
                <div
                  role="status"
                  className={`mt-6 flex items-start gap-3 border p-4 text-sm ${
                    status.type === 'success'
                      ? 'border-[#2E5C3E]/40 bg-[#2E5C3E]/5 text-[#2E5C3E]'
                      : 'border-[#9A3B3B]/40 bg-[#9A3B3B]/5 text-[#9A3B3B]'
                  }`}
                >
                  {status.type === 'success' ? (
                    <CheckCircle2 className="h-4 w-4 shrink-0 mt-0.5" />
                  ) : (
                    <AlertCircle className="h-4 w-4 shrink-0 mt-0.5" />
                  )}
                  <span>{status.text}</span>
                </div>
              )}

              <div className="mt-8">
                <button
                  type="submit"
                  disabled={submitting}
                  className="inline-flex items-center gap-3 border border-[var(--ink-primary)] bg-[var(--ink-primary)] px-8 py-3.5 text-xs uppercase tracking-[0.16em] text-[var(--bg-primary)] transition-colors hover:bg-[var(--accent)] hover:border-[var(--accent)] disabled:opacity-50 cursor-pointer"
                >
                  <span>{submitting ? 'Sending Enquiry...' : 'Submit Enquiry'}</span>
                  <ArrowRight className="h-3.5 w-3.5" />
                </button>
              </div>
            </form>
          </div>
        </div>
      </div>
    </section>
  )
}
