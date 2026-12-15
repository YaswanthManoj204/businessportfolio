export default function EditorialImage({
  src,
  alt = '',
  aspectClass = 'aspect-[4/3]',
  className = '',
  priority = false,
}) {
  if (!src) return null
  return (
    <div className={`overflow-hidden bg-[var(--bg-secondary)] ${aspectClass} ${className}`}>
      <img
        src={src}
        alt={alt}
        loading={priority ? 'eager' : 'lazy'}
        decoding={priority ? 'sync' : 'async'}
        className="h-full w-full object-cover object-center transition-transform duration-700 ease-out"
      />
    </div>
  )
}
