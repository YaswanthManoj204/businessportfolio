export function applyBrandingTokens(branding) {
  if (!branding) return
  const root = document.documentElement
  if (branding.primary_bg) root.style.setProperty('--bg-primary', branding.primary_bg)
  if (branding.secondary_bg) root.style.setProperty('--bg-secondary', branding.secondary_bg)
  if (branding.dark_bg) root.style.setProperty('--bg-dark', branding.dark_bg)
  if (branding.ink_primary) root.style.setProperty('--ink-primary', branding.ink_primary)
  if (branding.ink_secondary) root.style.setProperty('--ink-secondary', branding.ink_secondary)
  if (branding.accent_color) root.style.setProperty('--accent', branding.accent_color)
  if (branding.accent_hover) root.style.setProperty('--accent-hover', branding.accent_hover)
}

function upsertMeta(selector, attrName, attrValue, content) {
  if (!content) return
  let el = document.head.querySelector(selector)
  if (!el) {
    el = document.createElement('meta')
    el.setAttribute(attrName, attrValue)
    document.head.appendChild(el)
  }
  el.setAttribute('content', content)
}

export function applyDocumentSeo({ title, description, canonicalUrl, ogTitle, ogDescription, ogImage }) {
  if (title) {
    document.title = title
  }
  if (description) {
    upsertMeta('meta[name="description"]', 'name', 'description', description)
  }
  if (ogTitle || title) {
    upsertMeta('meta[property="og:title"]', 'property', 'og:title', ogTitle || title)
  }
  if (ogDescription || description) {
    upsertMeta('meta[property="og:description"]', 'property', 'og:description', ogDescription || description)
  }
  if (ogImage) {
    upsertMeta('meta[property="og:image"]', 'property', 'og:image', ogImage)
  }
  if (canonicalUrl) {
    let link = document.head.querySelector('link[rel="canonical"]')
    if (!link) {
      link = document.createElement('link')
      link.setAttribute('rel', 'canonical')
      document.head.appendChild(link)
    }
    link.setAttribute('href', canonicalUrl)
  }
}
