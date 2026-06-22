import { useState } from 'react'
import { useParams } from 'react-router-dom'
import { PageWrapper } from '../components/layout'
import { Card, Spinner, ErrorMessage, Badge, EmptyState } from '../components/common'
import { useFetch } from '../hooks'
import { apiDocService } from '../services'
import { FileCode2, ChevronDown, ChevronUp } from 'lucide-react'

const METHOD_COLORS = {
  GET: 'green', POST: 'blue', PUT: 'yellow', PATCH: 'yellow', DELETE: 'red',
}

function EndpointCard({ endpoint }) {
  const [open, setOpen] = useState(false)

  return (
    <Card className="overflow-hidden">
      <button
        className="w-full flex items-center gap-4 p-4 hover:bg-border/30 transition-colors text-left"
        onClick={() => setOpen(o => !o)}
      >
        <Badge variant={METHOD_COLORS[endpoint.method] || 'gray'} className="font-mono shrink-0 w-16 justify-center">
          {endpoint.method}
        </Badge>
        <span className="font-mono text-sm text-text flex-1">{endpoint.endpoint_path}</span>
        <span className="text-xs text-muted hidden md:block flex-1">{endpoint.description?.slice(0, 60)}…</span>
        {open ? <ChevronUp className="w-4 h-4 text-muted shrink-0" /> : <ChevronDown className="w-4 h-4 text-muted shrink-0" />}
      </button>

      {open && (
        <div className="border-t border-border px-4 pb-4 pt-4 space-y-4 animate-fade-in">
          <p className="text-sm text-muted">{endpoint.description}</p>

          {endpoint.request_schema && Object.keys(endpoint.request_schema).length > 0 && (
            <div>
              <div className="text-xs font-semibold text-muted uppercase tracking-wider mb-2">Request Schema</div>
              <pre className="p-3 bg-[#0D1117] border border-border rounded-lg text-xs font-mono text-text overflow-x-auto">
                {JSON.stringify(endpoint.request_schema, null, 2)}
              </pre>
            </div>
          )}

          {endpoint.response_schema && Object.keys(endpoint.response_schema).length > 0 && (
            <div>
              <div className="text-xs font-semibold text-muted uppercase tracking-wider mb-2">Response Schema</div>
              <pre className="p-3 bg-[#0D1117] border border-border rounded-lg text-xs font-mono text-text overflow-x-auto">
                {JSON.stringify(endpoint.response_schema, null, 2)}
              </pre>
            </div>
          )}
        </div>
      )}
    </Card>
  )
}

export default function APIDocsPage() {
  const { projectId } = useParams()
  const id = parseInt(projectId)
  const { data: apis, loading, error } = useFetch(() => apiDocService.getAll(id), [id])
  const [search, setSearch] = useState('')

  const filtered = (apis || []).filter(a =>
    a.endpoint_path.toLowerCase().includes(search.toLowerCase()) ||
    a.method.toLowerCase().includes(search.toLowerCase()) ||
    (a.description || '').toLowerCase().includes(search.toLowerCase())
  )

  const counts = (apis || []).reduce((acc, a) => {
    acc[a.method] = (acc[a.method] || 0) + 1
    return acc
  }, {})

  return (
    <PageWrapper projectId={id} title="API Documentation" subtitle="Auto-discovered endpoints with schemas">
      {loading && <div className="flex justify-center py-16"><Spinner size="lg" /></div>}
      {error && <ErrorMessage message={error} />}

      {!loading && apis?.length === 0 && (
        <EmptyState
          icon={FileCode2}
          title="No API endpoints detected"
          description="API endpoints are auto-detected from route decorators in Python, JS, Java, and more."
        />
      )}

      {apis?.length > 0 && (
        <div className="space-y-5 animate-fade-in">
          {/* Summary badges */}
          <div className="flex items-center gap-3 flex-wrap">
            <span className="text-sm text-muted">{apis.length} endpoints</span>
            {Object.entries(counts).map(([method, count]) => (
              <Badge key={method} variant={METHOD_COLORS[method] || 'gray'}>
                {method} × {count}
              </Badge>
            ))}
          </div>

          {/* Search */}
          <input
            type="text"
            value={search}
            onChange={e => setSearch(e.target.value)}
            placeholder="Filter endpoints…"
            className="input-field max-w-sm"
          />

          {/* Endpoint list */}
          <div className="space-y-2">
            {filtered.map(ep => (
              <EndpointCard key={ep.id} endpoint={ep} />
            ))}
            {filtered.length === 0 && (
              <p className="text-muted text-sm text-center py-8">No endpoints match your filter.</p>
            )}
          </div>
        </div>
      )}
    </PageWrapper>
  )
}
