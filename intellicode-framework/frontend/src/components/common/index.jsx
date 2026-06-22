import { clsx } from '../../utils'

export function Button({ children, variant = 'primary', size = 'md', className = '', loading = false, ...props }) {
  const base = 'inline-flex items-center justify-center gap-2 font-semibold rounded-lg transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed'
  const variants = {
    primary: 'bg-accent text-[#0D1117] hover:bg-blue-400',
    secondary: 'bg-card border border-border text-text hover:bg-border',
    danger: 'bg-danger text-white hover:bg-red-400',
    ghost: 'text-muted hover:text-text hover:bg-card',
  }
  const sizes = {
    sm: 'px-3 py-1.5 text-sm',
    md: 'px-4 py-2 text-sm',
    lg: 'px-6 py-3 text-base',
  }
  return (
    <button
      className={clsx(base, variants[variant], sizes[size], className)}
      disabled={loading || props.disabled}
      {...props}
    >
      {loading && <Spinner size="sm" />}
      {children}
    </button>
  )
}

export function Badge({ children, variant = 'gray', className = '' }) {
  const variants = {
    blue: 'bg-blue-900/40 text-[#58A6FF] border border-blue-800/50',
    green: 'bg-green-900/40 text-[#3FB950] border border-green-800/50',
    yellow: 'bg-yellow-900/40 text-[#D29922] border border-yellow-800/50',
    red: 'bg-red-900/40 text-[#F85149] border border-red-800/50',
    gray: 'bg-[#21262D] text-[#8B949E]',
    purple: 'bg-purple-900/40 text-purple-400 border border-purple-800/50',
  }
  return (
    <span className={clsx('inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-medium', variants[variant], className)}>
      {children}
    </span>
  )
}

export function Spinner({ size = 'md', className = '' }) {
  const sizes = { sm: 'w-3.5 h-3.5', md: 'w-5 h-5', lg: 'w-8 h-8' }
  return (
    <svg className={clsx('animate-spin text-accent', sizes[size], className)} fill="none" viewBox="0 0 24 24">
      <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
      <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
    </svg>
  )
}

export function Card({ children, className = '', ...props }) {
  return (
    <div className={clsx('bg-card border border-border rounded-xl', className)} {...props}>
      {children}
    </div>
  )
}

export function EmptyState({ icon: Icon, title, description, action }) {
  return (
    <div className="flex flex-col items-center justify-center py-16 text-center">
      {Icon && <Icon className="w-12 h-12 text-muted mb-4 opacity-50" />}
      <h3 className="text-lg font-semibold text-text mb-2">{title}</h3>
      <p className="text-muted text-sm max-w-sm mb-6">{description}</p>
      {action}
    </div>
  )
}

export function SectionHeader({ title, description, action }) {
  return (
    <div className="flex items-start justify-between mb-6">
      <div>
        <h2 className="text-xl font-bold text-text">{title}</h2>
        {description && <p className="text-muted text-sm mt-1">{description}</p>}
      </div>
      {action && <div>{action}</div>}
    </div>
  )
}

export function ErrorMessage({ message }) {
  if (!message) return null
  return (
    <div className="flex items-center gap-3 p-4 bg-red-900/20 border border-red-800/50 rounded-lg text-[#F85149] text-sm">
      <svg className="w-4 h-4 shrink-0" fill="currentColor" viewBox="0 0 20 20">
        <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
      </svg>
      {message}
    </div>
  )
}

export function CodeBlock({ code, language = 'text' }) {
  return (
    <div className="relative">
      <div className="flex items-center justify-between px-4 py-2 bg-[#0D1117] border border-border rounded-t-lg">
        <span className="text-xs text-muted font-mono">{language}</span>
        <button
          onClick={() => navigator.clipboard.writeText(code)}
          className="text-xs text-muted hover:text-text transition-colors"
        >
          Copy
        </button>
      </div>
      <pre className="bg-[#0D1117] border border-t-0 border-border rounded-b-lg p-4 overflow-x-auto text-sm font-mono text-text">
        <code>{code}</code>
      </pre>
    </div>
  )
}

export function TabNav({ tabs, active, onChange }) {
  return (
    <div className="flex gap-1 border-b border-border mb-6">
      {tabs.map(tab => (
        <button
          key={tab.id}
          onClick={() => onChange(tab.id)}
          className={clsx(
            'px-4 py-2.5 text-sm font-medium transition-all duration-200 border-b-2 -mb-px',
            active === tab.id
              ? 'border-accent text-accent'
              : 'border-transparent text-muted hover:text-text'
          )}
        >
          {tab.icon && <span className="mr-2">{tab.icon}</span>}
          {tab.label}
          {tab.count !== undefined && (
            <span className="ml-2 px-1.5 py-0.5 text-xs bg-border rounded-full">{tab.count}</span>
          )}
        </button>
      ))}
    </div>
  )
}
