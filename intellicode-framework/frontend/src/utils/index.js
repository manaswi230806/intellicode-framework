// Format dates
export const formatDate = (dateStr) => {
  if (!dateStr) return '—'
  return new Intl.DateTimeFormat('en-US', { month: 'short', day: 'numeric', year: 'numeric' }).format(new Date(dateStr))
}

export const formatDateTime = (dateStr) => {
  if (!dateStr) return '—'
  return new Intl.DateTimeFormat('en-US', {
    month: 'short', day: 'numeric', year: 'numeric',
    hour: '2-digit', minute: '2-digit',
  }).format(new Date(dateStr))
}

// Status helpers
export const STATUS_COLORS = {
  pending:    'badge-gray',
  processing: 'badge-yellow',
  complete:   'badge-green',
  failed:     'badge-red',
}

export const STATUS_LABELS = {
  pending: 'Pending',
  processing: 'Processing',
  complete: 'Complete',
  failed: 'Failed',
}

// Language colours for breakdown chart
export const LANG_COLORS = {
  Python: '#3572A5', JavaScript: '#F1E05A', TypeScript: '#3178C6',
  Java: '#B07219', 'C#': '#178600', Go: '#00ADD8', Ruby: '#701516',
  PHP: '#4F5D95', Rust: '#DEA584', HTML: '#E34C26', CSS: '#563D7C',
  SQL: '#E38C00', Markdown: '#083FA1',
}

export const getLangColor = (lang) => LANG_COLORS[lang] || '#8B949E'

// Truncate long strings
export const truncate = (str, n = 80) =>
  str && str.length > n ? str.slice(0, n) + '…' : str

// Method badge colour
export const METHOD_COLORS = {
  GET: 'badge-green', POST: 'badge-blue', PUT: 'badge-yellow',
  PATCH: 'badge-yellow', DELETE: 'badge-red',
}

export const clsx = (...args) =>
  args.filter(Boolean).join(' ')
