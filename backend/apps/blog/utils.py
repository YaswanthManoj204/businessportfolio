import math
import re
import bleach

ALLOWED_TAGS = [
    'p', 'br', 'h2', 'h3', 'h4', 'h5',
    'strong', 'b', 'em', 'i', 'u', 's',
    'blockquote', 'ul', 'ol', 'li',
    'a', 'img', 'figure', 'figcaption',
    'table', 'thead', 'tbody', 'tr', 'th', 'td',
    'hr', 'pre', 'code', 'span', 'div',
]

ALLOWED_ATTRIBUTES = {
    'a': ['href', 'title', 'target', 'rel'],
    'img': ['src', 'alt', 'title', 'width', 'height'],
    'figure': ['class'],
    'td': ['colspan', 'rowspan'],
    'th': ['colspan', 'rowspan'],
    'code': ['class'],
}

ALLOWED_PROTOCOLS = ['http', 'https', 'mailto']


def sanitize_html(raw_html: str) -> str:
    """Sanitize rich text HTML content to prevent XSS and unsafe script execution."""
    if not raw_html:
        return ''
    return bleach.clean(
        raw_html,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        protocols=ALLOWED_PROTOCOLS,
        strip=True,
    )


def calculate_reading_time(html_content: str) -> int:
    """Estimate reading time in minutes at ~220 words per minute."""
    if not html_content:
        return 1
    plain_text = re.sub(r'<[^>]+>', ' ', html_content)
    words = [w for w in plain_text.split() if w.strip()]
    return max(1, math.ceil(len(words) / 220))
