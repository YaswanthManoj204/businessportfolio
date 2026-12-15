import { useEffect, useState } from 'react'
import { Link, useNavigate, useParams, useSearchParams } from 'react-router-dom'
import { ArrowLeft, ArrowRight, Check, Link2 } from 'lucide-react'
import { fetchBlogDetail, fetchSiteSettings } from '../services/api'
import { applyBrandingTokens, applyDocumentSeo } from '../utils/seo'
import Navbar from '../components/Navbar'
import Footer from '../components/Footer'
import EditorialImage from '../components/EditorialImage'
import NotFoundPage from './NotFoundPage'

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('en-GB', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
  })
}

export default function BlogDetailPage() {
  const { slug } = useParams()
  const [searchParams] = useSearchParams()
  const navigate = useNavigate()
  const previewToken = searchParams.get('preview') || ''

  const [post, setPost] = useState(null)
  const [related, setRelated] = useState([])
  const [isPreview, setIsPreview] = useState(false)
  const [siteData, setSiteData] = useState(null)
  const [notFound, setNotFound] = useState(false)
  const [loading, setLoading] = useState(true)
  const [copied, setCopied] = useState(false)

  useEffect(() => {
    fetchSiteSettings()
      .then((site) => {
        setSiteData(site)
        applyBrandingTokens(site.branding)
      })
      .catch(() => null)
  }, [])

  useEffect(() => {
    let active = true
    setLoading(true)
    setNotFound(false)

    fetchBlogDetail(slug, previewToken)
      .then((res) => {
        if (!active) return
        if (res.redirect_to_slug) {
          navigate(`/blogs/${res.redirect_to_slug}`, { replace: true })
          return
        }
        setPost(res.post)
        setRelated(res.related || [])
        setIsPreview(Boolean(res.is_preview))

        if (res.post?.seo) {
          applyDocumentSeo({
            title: res.post.seo.seo_title || res.post.title,
            description: res.post.seo.seo_description || res.post.excerpt,
            canonicalUrl: res.post.seo.canonical_url,
            ogTitle: res.post.seo.og_title,
            ogDescription: res.post.seo.og_description,
            ogImage: res.post.seo.og_image,
          })
        }
      })
      .catch((err) => {
        if (!active) return
        if (err.status === 404) {
          setNotFound(true)
        }
      })
      .finally(() => {
        if (active) setLoading(false)
      })

    return () => {
      active = false
    }
  }, [slug, previewToken, navigate])

  if (!loading && notFound) {
    return <NotFoundPage />
  }

  const navItems = [
    { id: 'about', label: 'About' },
    { id: 'expertise', label: 'Expertise' },
    { id: 'ventures', label: 'Ventures' },
    { id: 'journey', label: 'Journey' },
    { id: 'contact', label: 'Contact' },
  ]

  const shareUrl = typeof window !== 'undefined' ? window.location.href : ''

  const handleCopyLink = () => {
    if (navigator.clipboard && shareUrl) {
      navigator.clipboard.writeText(shareUrl)
      setCopied(true)
      setTimeout(() => setCopied(false), 2000)
    }
  }

  return (
    <div className="min-h-screen flex flex-col bg-[var(--bg-primary)]">
      <Navbar
        siteName={siteData?.site?.site_name || 'Julian Mercer'}
        navItems={navItems}
      />

      <main className="flex-1">
        {loading ? (
          <div className="mx-auto max-w-3xl px-6 py-24">
            <p className="eyebrow-label text-[var(--ink-secondary)]">Loading Article...</p>
          </div>
        ) : post ? (
          <article>
            {isPreview && (
              <div className="bg-[var(--accent)] text-[#F6F3EE] text-center py-2.5 px-4 text-xs uppercase tracking-[0.14em]">
                Draft Preview Mode &mdash; This article is not yet publicly visible
              </div>
            )}

            {/* Article Header */}
            <header className="mx-auto max-w-3xl px-6 pt-12 pb-10 md:pt-16">
              <div className="mb-8 flex items-center justify-between">
                <Link
                  to="/blogs"
                  className="inline-flex items-center gap-2 text-xs uppercase tracking-[0.14em] text-[var(--ink-secondary)] hover:text-[var(--ink-primary)]"
                >
                  <ArrowLeft className="h-3.5 w-3.5" />
                  <span>Back to Journal</span>
                </Link>

                {post.category && (
                  <span className="eyebrow-label text-[var(--accent-hover)]">
                    {post.category.name}
                  </span>
                )}
              </div>

              <h1 className="hero-title text-[var(--ink-primary)] mb-6">
                {post.title}
              </h1>

              <p className="editorial-lead text-[var(--ink-secondary)] mb-8">
                {post.excerpt}
              </p>

              <div className="flex flex-wrap items-center justify-between gap-4 border-t border-b border-[var(--border-light)] py-4 text-xs text-[var(--ink-secondary)]">
                <div className="flex items-center gap-3">
                  {post.author?.avatar && (
                    <img
                      src={post.author.avatar}
                      alt={post.author.avatar_alt || post.author.name}
                      className="h-9 w-9 rounded-full object-cover"
                    />
                  )}
                  <div>
                    <p className="font-medium text-[var(--ink-primary)]">{post.author?.name}</p>
                    {post.author?.role && <p className="text-[var(--ink-muted)]">{post.author.role}</p>}
                  </div>
                </div>
                <div className="tabular-nums">
                  {formatDate(post.published_at)} &middot; {post.reading_time_minutes} min read
                </div>
              </div>
            </header>

            {/* Featured Photograph */}
            {post.featured_image && (
              <div className="mx-auto max-w-5xl px-6 mb-12">
                <figure>
                  <EditorialImage
                    src={post.featured_image}
                    alt={post.featured_image_alt || post.title}
                    aspectClass="aspect-[16/9]"
                    priority
                  />
                  {post.featured_image_alt && (
                    <figcaption className="mt-3 text-xs text-[var(--ink-muted)]">
                      {post.featured_image_alt}
                    </figcaption>
                  )}
                </figure>
              </div>
            )}

            {/* Sanitized Rich Text Body */}
            <div className="mx-auto max-w-[68ch] px-6 pb-16">
              <div
                className="editorial-prose"
                dangerouslySetInnerHTML={{ __html: post.content }}
              />

              {/* Tags & Sharing */}
              <div className="mt-14 border-t border-b border-[var(--border-light)] py-6 flex flex-col gap-5 sm:flex-row sm:items-center sm:justify-between">
                <div className="flex flex-wrap gap-3">
                  {post.tags?.map((tag) => (
                    <span key={tag.id} className="text-xs uppercase tracking-[0.12em] text-[var(--ink-muted)]">
                      #{tag.name}
                    </span>
                  ))}
                </div>

                <div className="flex items-center gap-5 text-xs uppercase tracking-[0.14em]">
                  <button
                    type="button"
                    onClick={handleCopyLink}
                    className="inline-flex items-center gap-1.5 text-[var(--ink-primary)] hover:text-[var(--accent-hover)] cursor-pointer"
                  >
                    {copied ? <Check className="h-3.5 w-3.5" /> : <Link2 className="h-3.5 w-3.5" />}
                    <span>{copied ? 'Copied' : 'Copy Link'}</span>
                  </button>
                  <a
                    href={`https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(shareUrl)}`}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-[var(--ink-secondary)] hover:text-[var(--ink-primary)]"
                  >
                    LinkedIn
                  </a>
                  <a
                    href={`https://x.com/intent/tweet?url=${encodeURIComponent(shareUrl)}&text=${encodeURIComponent(post.title)}`}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-[var(--ink-secondary)] hover:text-[var(--ink-primary)]"
                  >
                    X
                  </a>
                </div>
              </div>
            </div>

            {/* Related Articles */}
            {related.length > 0 && (
              <section className="border-t border-[var(--border-light)] bg-[var(--bg-secondary)]">
                <div className="mx-auto max-w-[1380px] px-6 py-16 md:px-10 lg:px-14">
                  <div className="mb-10 flex items-center justify-between">
                    <h2 className="font-display text-3xl text-[var(--ink-primary)]">
                      Further Reading
                    </h2>
                    <Link
                      to="/blogs"
                      className="inline-flex items-center gap-1.5 text-xs uppercase tracking-[0.14em] text-[var(--ink-primary)] hover:text-[var(--accent-hover)]"
                    >
                      <span>All Articles</span>
                      <ArrowRight className="h-3.5 w-3.5" />
                    </Link>
                  </div>

                  <div className="grid grid-cols-1 gap-10 md:grid-cols-3">
                    {related.map((item) => (
                      <article key={item.id}>
                        <Link to={`/blogs/${item.slug}`} className="block mb-4">
                          <EditorialImage
                            src={item.featured_image}
                            alt={item.featured_image_alt || item.title}
                            aspectClass="aspect-[16/10]"
                          />
                        </Link>
                        <p className="eyebrow-label text-[var(--accent-hover)] mb-2">
                          {item.category?.name || 'Journal'}
                        </p>
                        <h3 className="font-display text-2xl text-[var(--ink-primary)] leading-snug mb-2">
                          <Link to={`/blogs/${item.slug}`} className="hover:text-[var(--accent-hover)]">
                            {item.title}
                          </Link>
                        </h3>
                        <p className="text-xs text-[var(--ink-muted)]">
                          {formatDate(item.published_at)} &middot; {item.reading_time_minutes} min read
                        </p>
                      </article>
                    ))}
                  </div>
                </div>
              </section>
            )}
          </article>
        ) : null}
      </main>

      <Footer
        siteSettings={siteData?.site}
        socialLinks={siteData?.social_links}
        navItems={navItems}
      />
    </div>
  )
}
