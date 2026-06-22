import { useState } from 'react'
import { useParams } from 'react-router-dom'
import { PageWrapper } from '../components/layout'
import { Card, Spinner, ErrorMessage, Badge, EmptyState, TabNav } from '../components/common'
import { useFetch } from '../hooks'
import { explanationService } from '../services'
import { BookOpen, FileText, Box, Zap } from 'lucide-react'

const TYPE_ICONS = { file: FileText, class: Box, function: Zap }
const TYPE_COLORS = { file: 'blue', class: 'purple', function: 'green' }

export default function ExplanationsPage() {
  const { projectId } = useParams()
  const id = parseInt(projectId)
  const { data: explanations, loading, error } = useFetch(() => explanationService.getAll(id), [id])
  const [activeType, setActiveType] = useState('all')
  const [search, setSearch] = useState('')

  const counts = (explanations || []).reduce((acc, e) => {
    acc[e.explanation_type] = (acc[e.explanation_type] || 0) + 1
    return acc
  }, {})

  const tabs = ['all', 'file', 'class', 'function'].map(t => ({
    id: t,
    label: t === 'all' ? 'All' : t.charAt(0).toUpperCase() + t.slice(1),
    count: t === 'all' ? explanations?.length : counts[t] || 0,
  }))

  const filtered = (explanations || []).filter(e => {
    const matchType = activeType === 'all' || e.explanation_type === activeType
    const matchSearch = !search ||
      e.target_name?.toLowerCase().includes(search.toLowerCase()) ||
      e.file_path?.toLowerCase().includes(search.toLowerCase())
    return matchType && matchSearch
  })

  return (
    <PageWrapper projectId={id} title="Code Explanations" subtitle="Plain-English explanations of files, classes, and functions">
      {loading && <div className="flex justify-center py-16"><Spinner size="lg" /></div>}
      {error && <ErrorMessage message={error} />}

      {!loading && explanations?.length === 0 && (
        <EmptyState
          icon={BookOpen}
          title="No explanations yet"
          description="Code explanations are generated for files, classes, and functions found in your project."
        />
      )}

      {explanations?.length > 0 && (
        <div className="space-y-5 animate-fade-in">
          <TabNav tabs={tabs} active={activeType} onChange={setActiveType} />

          <input
            type="text"
            value={search}
            onChange={e => setSearch(e.target.value)}
            placeholder="Search by name or file path…"
            className="input-field max-w-sm"
          />

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {filtered.map(exp => {
              const Icon = TYPE_ICONS[exp.explanation_type] || FileText
              return (
                <Card key={exp.id} className="p-5">
                  <div className="flex items-start gap-3 mb-3">
                    <div className="w-8 h-8 rounded-lg bg-accent/10 border border-accent/20 flex items-center justify-center shrink-0 mt-0.5">
                      <Icon className="w-4 h-4 text-accent" />
                    </div>
                    <div className="min-w-0">
                      <div className="flex items-center gap-2 mb-0.5 flex-wrap">
                        <Badge variant={TYPE_COLORS[exp.explanation_type] || 'gray'}>
                          {exp.explanation_type}
                        </Badge>
                        <span className="font-mono text-sm text-text truncate">
                          {exp.target_name}
                        </span>
                      </div>
                      <div className="font-mono text-xs text-muted truncate">{exp.file_path}</div>
                    </div>
                  </div>
                  <p className="text-sm text-muted leading-relaxed">{exp.explanation}</p>
                </Card>
              )
            })}
            {filtered.length === 0 && (
              <p className="text-muted text-sm text-center py-8 col-span-2">No explanations match your filter.</p>
            )}
          </div>
        </div>
      )}
    </PageWrapper>
  )
}
