const API_BASE = (import.meta.env.VITE_API_BASE_URL || '').replace(/\/$/, '')

async function request(path, options = {}) {
  const url = `${API_BASE}${path}`
  const res = await fetch(url, {
    headers: {
      'Content-Type': 'application/json',
      ...(options.headers || {}),
    },
    ...options,
  })

  const data = await res.json().catch(() => null)
  if (!res.ok) {
    const error = new Error(data?.detail || `Request failed with status ${res.status}`)
    error.status = res.status
    error.data = data
    throw error
  }
  return data
}

export function fetchHomepageData() {
  return request('/api/homepage/')
}

export function fetchSiteSettings() {
  return request('/api/site-settings/')
}

export function fetchSeoSettings() {
  return request('/api/seo/')
}

export function fetchBlogList({ page = 1, search = '', category = '' } = {}) {
  const params = new URLSearchParams()
  if (page > 1) params.set('page', String(page))
  if (search) params.set('search', search)
  if (category) params.set('category', category)
  const qs = params.toString()
  return request(`/api/blogs/${qs ? `?${qs}` : ''}`)
}

export function fetchBlogCategories() {
  return request('/api/blog-categories/')
}

export function fetchBlogDetail(slug, previewToken = '') {
  const qs = previewToken ? `?preview=${encodeURIComponent(previewToken)}` : ''
  return request(`/api/blogs/${encodeURIComponent(slug)}/${qs}`)
}

export function submitContactEnquiry(payload) {
  return request('/api/contact/', {
    method: 'POST',
    body: JSON.stringify(payload),
  })
}
