import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { ArrowRight, Search } from 'lucide-react'
import {
  fetchBlogCategories,
  fetchBlogList,
  fetchSeoSettings,
  fetchSiteSettings,
} from '../services/api'
import { applyBrandingTokens, applyDocumentSeo } from '../utils/seo'
import Navbar from '../components/Navbar'
import Footer from '../components/Footer'
import EditorialImage from '../components/EditorialImage'

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('en-GB', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
  })
}

export default function BlogListPage() {
  const [posts, setPosts] = useState([])
  const [categories, setCategories] = useState([])
  const [siteData, setSiteData] = useState(null)
  const [selectedCategory, setSelectedCategory] = useState('')
  const [searchInput, setSearchInput] = useState('')
  const [searchQuery, setSearchQuery] = useState('')
  const [page, setPage] = useState(1)
  const [totalCount, setTotalCount] = useState(0)
  const [hasNext, setHasNext] = useState(false)
  const [hasPrev, setHasPrev] = useState(false)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    Promise.all([
      fetchSiteSettings().catch(() => null),
      fetchBlogCategories().catch(() => []),
      fetchSeoSettings().catch(() => null),
    ]).then(([site, cats, seo]) => {
      if (site) {
        setSiteData(site)
        applyBrandingTokens(site.branding)
      }
      if (Array.isArray(cats)) setCategories(cats)
      if (seo?.blog_listing) {
        applyDocumentSeo({
          title: seo.blog_listing.seo_title || 'Journal & Perspectives',
          description: seo.blog_listing.meta_description,
          canonicalUrl: seo.blog_listing.canonical_url,
          ogTitle: seo.blog_listing.og_title,
          ogDescription: seo.blog_listing.og_description,
          ogImage: seo.blog_listing.og_image || seo.global?.default_og_image,
        })
      }
    })
  }, [])

  useEffect(() => {
    let active = true
    setLoading(true)
    setError('')
    fetchBlogList({ page, search: searchQuery, category: selectedCategory })
      .then((res) => {
        if (!active) return
        setPosts(res.results || [])
        setTotalCount(res.count || 0)
        setHasNext(Boolean(res.next))
        setHasPrev(Boolean(res.previous))
      })
      .catch((err) => {
        if (!active) return
        setError(err.message || 'Unable to load articles.')
      })
      .finally(() => {
        if (active) setLoading(false)
      })
    return () => {
      active = false
    }
  }, [page, searchQuery, selectedCategory])

  const handleSearchSubmit = (e) => {
    e.preventDefault()
    setPage(1)
    setSearchQuery(searchInput.trim())
  }

  const featuredPost =
    page === 1 && !searchQuery && !selectedCategory
      ? posts.find((p) => p.is_featured) || posts[0]
      : null

  const remainingPosts = featuredPost
    ? posts.filter((p) => p.id !== featuredPost.id)
    : posts

  const navItems = [
    { id: 'about', label: 'About' },
    { id: 'expertise', label: 'Expertise' },
    { id: 'ventures', label: 'Ventures' },
    { id: 'journey', label: 'Journey' },
    { id: 'contact', label: 'Contact' },
  ]

  return (
    <div className="min-h-screen flex flex-col bg-[var(--bg-primary)]">
      <Navbar
        siteName={siteData?.site?.site_name || 'Julian Mercer'}
        navItems={navItems}
      />

      <main className="flex-1">
        {/* Editorial Masthead */}
        <section className="border-b border-[var(--border-light)]">
          <div className="mx-auto max-w-[1380px] px-6 pt-14 pb-12 md:px-10 md:pt-20 md:pb-16 lg:px-14">
            <p className="eyebrow-label text-[var(--accent-hover)] mb-4">Editorial Journal</p>
            <div className="grid grid-cols-1 gap-8 lg:grid-cols-12 lg:items-end">
              <div className="lg:col-span-7">
                <h1 className="hero-title text-[var(--ink-primary)]">
                  Journal &amp; Perspectives
                </h1>
              </div>
              <div className="lg:col-span-5">
                <p className="text-base leading-relaxed text-[var(--ink-secondary)]">
                  Essays, field notes, and boardroom perspectives on industrial strategy, patient capital, and European governance.
                </p>
              </div>
            </div>

            {/* Category Filters & Search */}
            <div className="mt-12 flex flex-col gap-6 border-t border-[var(--border-light)] pt-7 md:flex-row md:items-center md:justify-between">
              <div className="flex flex-wrap items-center gap-6" role="tablist" aria-label="Blog Categories">
                <button
                  type="button"
                  role="tab"
                  aria-selected={selectedCategory === ''}
                  onClick={() => {
                    setSelectedCategory('')
                    setPage(1)
                  }}
                  className={`eyebrow-label pb-1.5 border-b transition-colors cursor-pointer ${
                    selectedCategory === ''
                      ? 'text-[var(--ink-primary)] border-[var(--accent)]'
                      : 'text-[var(--ink-secondary)] border-transparent hover:text-[var(--ink-primary)]'
                  }`}
                >
                  All Articles
                </button>
                {categories.map((cat) => (
                  <button
                    key={cat.id}
                    type="button"
                    role="tab"
                    aria-selected={selectedCategory === cat.slug}
                    onClick={() => {
                      setSelectedCategory(cat.slug)
                      setPage(1)
                    }}
                    className={`eyebrow-label pb-1.5 border-b transition-colors cursor-pointer ${
                      selectedCategory === cat.slug
                        ? 'text-[var(--ink-primary)] border-[var(--accent)]'
                        : 'text-[var(--ink-secondary)] border-transparent hover:text-[var(--ink-primary)]'
                    }`}
                  >
                    {cat.name}
                  </button>
                ))}
              </div>

              <form onSubmit={handleSearchSubmit} className="relative w-full md:w-72">
                <label htmlFor="blog-search" className="sr-only">
                  Search articles
                </label>
                <input
                  id="blog-search"
                  type="search"
                  value={searchInput}
                  onChange={(e) => setSearchInput(e.target.value)}
                  placeholder="Search essays..."
                  className="w-full border-b border-[var(--border-light)] bg-transparent py-2 pr-8 text-sm text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)] focus:border-[var(--ink-primary)] focus:outline-none"
                />
                <button
                  type="submit"
                  aria-label="Search"
                  className="absolute right-0 top-1/2 -translate-y-1/2 p-1 text-[var(--ink-secondary)] hover:text-[var(--ink-primary)] cursor-pointer"
                >
                  <Search className="h-4 w-4" />
                </button>
              </form>
            </div>
          </div>
        </section>

        {/* Articles Content */}
        <section className="mx-auto max-w-[1380px] px-6 py-16 md:px-10 lg:px-14">
          {loading ? (
            <p className="eyebrow-label text-[var(--ink-secondary)] py-12">Loading articles...</p>
          ) : error ? (
            <div className="py-12">
              <p className="text-sm text-[#9A3B3B]">{error}</p>
            </div>
          ) : posts.length === 0 ? (
            <div className="border border-[var(--border-light)] bg-[var(--bg-secondary)] p-12 text-center">
              <h2 className="font-display text-3xl text-[var(--ink-primary)] mb-3">
                No Articles Found
              </h2>
              <p className="text-sm text-[var(--ink-secondary)] mb-6">
                No published articles match your current search or category selection.
              </p>
              {(searchQuery || selectedCategory) && (
                <button
                  type="button"
                  onClick={() => {
                    setSearchInput('')
                    setSearchQuery('')
                    setSelectedCategory('')
                    setPage(1)
                  }}
                  className="border border-[var(--ink-primary)] px-6 py-2.5 text-xs uppercase tracking-[0.14em] cursor-pointer"
                >
                  Reset Filters
                </button>
              )}
            </div>
          ) : (
            <>
              {/* Featured Lead Article */}
              {featuredPost && (
                <article className="mb-16 grid grid-cols-1 gap-10 border-b border-[var(--border-light)] pb-16 lg:grid-cols-12 lg:items-center">
                  <Link
                    to={`/blogs/${featuredPost.slug}`}
                    className="lg:col-span-7 block overflow-hidden"
                  >
                    <EditorialImage
                      src={featuredPost.featured_image}
                      alt={featuredPost.featured_image_alt || featuredPost.title}
                      aspectClass="aspect-[16/10]"
                      priority
                    />
                  </Link>
                  <div className="lg:col-span-5">
                    <div className="flex items-center gap-3 text-xs uppercase tracking-[0.14em] text-[var(--accent-hover)] mb-4">
                      <span>Featured</span>
                      {featuredPost.category && (
                        <>
                          <span>&middot;</span>
                          <span>{featuredPost.category.name}</span>
                        </>
                      )}
                    </div>
                    <h2 className="font-display text-3xl md:text-4xl font-medium text-[var(--ink-primary)] leading-tight mb-4">
                      <Link
                        to={`/blogs/${featuredPost.slug}`}
                        className="hover:text-[var(--accent-hover)] transition-colors"
                      >
                        {featuredPost.title}
                      </Link>
                    </h2>
                    <p className="text-base leading-relaxed text-[var(--ink-secondary)] mb-6">
                      {featuredPost.excerpt}
                    </p>
                    <div className="flex items-center justify-between text-xs text-[var(--ink-muted)] mb-7">
                      <span>{featuredPost.author?.name}</span>
                      <span>
                        {formatDate(featuredPost.published_at)} &middot; {featuredPost.reading_time_minutes} min read
                      </span>
                    </div>
                    <Link
                      to={`/blogs/${featuredPost.slug}`}
                      className="inline-flex items-center gap-2 border-b border-[var(--ink-primary)] pb-1 text-xs uppercase tracking-[0.16em] text-[var(--ink-primary)] hover:border-[var(--accent)] hover:text-[var(--accent-hover)]"
                    >
                      <span>Read Essay</span>
                      <ArrowRight className="h-3.5 w-3.5" />
                    </Link>
                  </div>
                </article>
              )}

              {/* Remaining Editorial Grid */}
              {remainingPosts.length > 0 && (
                <div className="grid grid-cols-1 gap-x-12 gap-y-16 md:grid-cols-2">
                  {remainingPosts.map((post) => (
                    <article key={post.id} className="flex flex-col border-b border-[var(--border-light)] pb-10">
                      <Link to={`/blogs/${post.slug}`} className="block mb-6">
                        <EditorialImage
                          src={post.featured_image}
                          alt={post.featured_image_alt || post.title}
                          aspectClass="aspect-[16/10]"
                        />
                      </Link>
                      <div className="flex items-center gap-3 text-xs uppercase tracking-[0.14em] text-[var(--ink-muted)] mb-3">
                        {post.category && (
                          <span className="text-[var(--accent-hover)]">{post.category.name}</span>
                        )}
                        {post.category && <span>&middot;</span>}
                        <span>{post.reading_time_minutes} min read</span>
                      </div>
                      <h2 className="font-display text-2xl md:text-3xl font-medium text-[var(--ink-primary)] leading-snug mb-3">
                        <Link
                          to={`/blogs/${post.slug}`}
                          className="hover:text-[var(--accent-hover)] transition-colors"
                        >
                          {post.title}
                        </Link>
                      </h2>
                      <p className="text-sm leading-relaxed text-[var(--ink-secondary)] mb-6 flex-1">
                        {post.excerpt}
                      </p>
                      <div className="flex items-center justify-between text-xs text-[var(--ink-muted)]">
                        <span>
                          {post.author?.name} &middot; {formatDate(post.published_at)}
                        </span>
                        <Link
                          to={`/blogs/${post.slug}`}
                          className="inline-flex items-center gap-1.5 uppercase tracking-[0.14em] text-[var(--ink-primary)] hover:text-[var(--accent-hover)]"
                        >
                          <span>Read</span>
                          <ArrowRight className="h-3.5 w-3.5" />
                        </Link>
                      </div>
                    </article>
                  ))}
                </div>
              )}

              {/* Pagination */}
              {(hasPrev || hasNext) && (
                <div className="mt-14 flex items-center justify-between border-t border-[var(--border-light)] pt-8">
                  <button
                    type="button"
                    disabled={!hasPrev}
                    onClick={() => setPage((p) => Math.max(1, p - 1))}
                    className="border border-[var(--border-light)] px-5 py-2.5 text-xs uppercase tracking-[0.14em] disabled:opacity-40 cursor-pointer"
                  >
                    Previous
                  </button>
                  <span className="text-xs text-[var(--ink-secondary)] tabular-nums">
                    Page {page} &middot; {totalCount} Articles
                  </span>
                  <button
                    type="button"
                    disabled={!hasNext}
                    onClick={() => setPage((p) => p + 1)}
                    className="border border-[var(--border-light)] px-5 py-2.5 text-xs uppercase tracking-[0.14em] disabled:opacity-40 cursor-pointer"
                  >
                    Next
                  </button>
                </div>
              )}
            </>
          )}
        </section>
      </main>

      <Footer
        siteSettings={siteData?.site}
        socialLinks={siteData?.social_links}
        navItems={navItems}
      />
    </div>
  )
}
