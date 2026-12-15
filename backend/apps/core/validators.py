import os
from django.core.exceptions import ValidationError


ALLOWED_IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp'}
ALLOWED_FAVICON_EXTENSIONS = {'.png', '.ico', '.webp'}
MAX_IMAGE_SIZE_MB = 5


def validate_image_file(file):
    """Validate uploaded image extension and maximum file size."""
    if not file:
        return
    ext = os.path.splitext(file.name)[1].lower()
    if ext not in ALLOWED_IMAGE_EXTENSIONS:
        raise ValidationError(
            f'Unsupported image format "{ext}". Allowed formats: JPG, JPEG, PNG, WEBP.'
        )
    if file.size > MAX_IMAGE_SIZE_MB * 1024 * 1024:
        raise ValidationError(f'Image file size must not exceed {MAX_IMAGE_SIZE_MB} MB.')


def validate_favicon_file(file):
    """Validate uploaded favicon extension and size."""
    if not file:
        return
    ext = os.path.splitext(file.name)[1].lower()
    if ext not in ALLOWED_FAVICON_EXTENSIONS:
        raise ValidationError('Favicon must be PNG, ICO, or WEBP.')
    if file.size > 1 * 1024 * 1024:
        raise ValidationError('Favicon file size must not exceed 1 MB.')
