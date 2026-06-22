import { useState } from 'react'
import { useParams } from 'react-router-dom'
import { PageWrapper } from '../components/layout'
import { Card, Spinner, ErrorMessage, Badge, EmptyState, TabNav, CodeBlock } from '../components/common'
import { useFetch } from '../hooks'
import { testCaseService } from '../services'
import { TestTube2 } from 'lucide-react'

const TYPE_COLORS = { unit: 'blue', integration: 'green', edge: 'yellow' }

export default function TestCasesPage() {
  const { projectId } = useParams()
  const id = parseInt(projectId)
  const { data: tests, loading, error } = useFetch(() => testCaseService.getAll(id), [id])
  const [activeType, setActiveType] = useState('all')
  const [search, setSearch] = useState('')

  const types = ['all', 'unit', 'integration', 'edge']
  const filtered = (tests || []).filter(t => {
    const matchType = activeType === 'all' || t.test_type === activeType
    const matchSearch = !search || t.target_function?.toLowerCase().includes(search.toLowerCase()) ||
      t.target_file?.toLowerCase().includes(search.toLowerCase())
    return matchType && matchSearch
  })

  const counts = (tests || []).reduce((acc, t) => {
    acc[t.test_type] = (acc[t.test_type] || 0) + 1
    return acc
  }, {})

  const tabs = types.map(t => ({
    id: t,
    label: t === 'all' ? 'All' : t.charAt(0).toUpperCase() + t.slice(1),
    count: t === 'all' ? tests?.length : counts[t] || 0,
  }))

  return (
    <PageWrapper projectId={id} title="Test Cases" subtitle="AI-generated unit, integration and edge case tests">
      {loading && <div className="flex justify-center py-16"><Spinner size="lg" /></div>}
      {error && <ErrorMessage message={error} />}

      {!loading && tests?.length === 0 && (
        <EmptyState
          icon={TestTube2}
          title="No test cases generated"
          description="Test cases are generated from detected functions and API endpoints."
        />
      )}

      {tests?.length > 0 && (
        <div className="space-y-5 animate-fade-in">
          <TabNav tabs={tabs} active={activeType} onChange={setActiveType} />

          <input
            type="text"
            value={search}
            onChange={e => setSearch(e.target.value)}
            placeholder="Filter by function or file…"
            className="input-field max-w-sm"
          />

          <div className="space-y-4">
            {filtered.map(tc => (
              <Card key={tc.id} className="p-5">
                <div className="flex items-start justify-between mb-3">
                  <div>
                    <div className="flex items-center gap-2 mb-1">
                      <Badge variant={TYPE_COLORS[tc.test_type] || 'gray'}>
                        {tc.test_type}
                      </Badge>
                      {tc.target_function && (
                        <span className="font-mono text-sm text-accent">{tc.target_function}()</span>
                      )}
                    </div>
                    <div className="text-xs text-muted font-mono">{tc.target_file}</div>
                  </div>
                </div>
                <CodeBlock code={tc.test_code} language="python / javascript" />
              </Card>
            ))}
            {filtered.length === 0 && (
              <p className="text-muted text-sm text-center py-8">No test cases match your filter.</p>
            )}
          </div>
        </div>
      )}
    </PageWrapper>
  )
}
