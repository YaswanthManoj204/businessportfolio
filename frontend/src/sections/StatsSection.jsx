import CountUpValue from '../components/CountUpValue'

export default function StatsSection({ statistics = [] }) {
  if (!statistics.length) return null

  return (
    <section
      aria-label="Key Career Metrics"
      className="bg-[var(--bg-dark)] text-[#F6F3EE] border-b border-[var(--border-dark)]"
    >
      <div className="mx-auto max-w-[1380px] px-6 py-14 md:px-10 md:py-18 lg:px-14">
        <div className="grid grid-cols-1 divide-y divide-[var(--border-dark)] sm:grid-cols-2 sm:divide-y-0 lg:grid-cols-4 lg:divide-x">
          {statistics.map((stat, idx) => (
            <div
              key={stat.id}
              className={`py-6 sm:py-4 ${idx > 0 ? 'lg:pl-10' : ''} ${idx < statistics.length - 1 ? 'lg:pr-8' : ''}`}
            >
              <div className="font-display text-4xl md:text-5xl font-medium tracking-[-0.02em] text-[#F6F3EE]">
                <CountUpValue value={stat.value} prefix={stat.prefix} suffix={stat.suffix} />
              </div>
              <p className="mt-2.5 text-xs uppercase tracking-[0.14em] text-[#A39D93]">
                {stat.label}
              </p>
            </div>
          ))}
        </div>
      </div>
    </section>
  )
}
