import { useState } from 'react'
import { useParams } from 'react-router-dom'
import { PageWrapper } from '../components/layout'
import { Card, Spinner, ErrorMessage, TabNav, EmptyState } from '../components/common'
import { MermaidRenderer } from '../components/diagrams/MermaidRenderer'
import { useFetch } from '../hooks'
import { diagramService } from '../services'
import { GitBranch } from 'lucide-react'

export default function DiagramsPage() {
  const { projectId } = useParams()
  const id = parseInt(projectId)
  const { data: diagrams, loading, error } = useFetch(() => diagramService.getAll(id), [id])
  const [active, setActive] = useState(null)

  const tabs = (diagrams || []).map(d => ({
    id: String(d.id),
    label: d.diagram_name,
    count: undefined,
  }))

  const activeDiagram = diagrams?.find(d => String(d.id) === active) || diagrams?.[0]

  return (
    <PageWrapper projectId={id} title="UML Diagrams" subtitle="Auto-generated Mermaid.js diagrams">
      {loading && <div className="flex justify-center py-16"><Spinner size="lg" /></div>}
      {error && <ErrorMessage message={error} />}
      {!loading && diagrams?.length === 0 && (
        <EmptyState
          icon={GitBranch}
          title="No diagrams yet"
          description="Run an analysis to generate class, sequence, and component diagrams."
        />
      )}
      {diagrams?.length > 0 && (
        <div className="animate-fade-in">
          <TabNav
            tabs={tabs}
            active={active || String(diagrams[0]?.id)}
            onChange={setActive}
          />
          {activeDiagram && (
            <Card className="p-6">
              <div className="flex items-center justify-between mb-4">
                <h3 className="font-semibold text-text">{activeDiagram.diagram_name}</h3>
                <span className="text-xs text-muted font-mono bg-border px-2 py-1 rounded">
                  {activeDiagram.diagram_type}
                </span>
              </div>
              <MermaidRenderer code={activeDiagram.mermaid_code} />
              <details className="mt-4">
                <summary className="text-xs text-muted cursor-pointer hover:text-text transition-colors">
                  View Mermaid source
                </summary>
                <pre className="mt-3 p-4 bg-[#0D1117] border border-border rounded-lg text-xs font-mono text-muted overflow-x-auto">
                  {activeDiagram.mermaid_code}
                </pre>
              </details>
            </Card>
          )}
        </div>
      )}
    </PageWrapper>
  )
}
