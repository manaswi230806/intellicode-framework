import { useParams } from 'react-router-dom'
import { PageWrapper } from '../components/layout'
import { Card, Spinner, ErrorMessage, EmptyState } from '../components/common'
import { useFetch } from '../hooks'
import { documentationService } from '../services'
import { Map } from 'lucide-react'

export default function OnboardingPage() {
  const { projectId } = useParams()
  const id = parseInt(projectId)
  const { data: doc, loading, error } = useFetch(() => documentationService.get(id), [id])

  return (
    <PageWrapper projectId={id} title="Onboarding Guide" subtitle="Step-by-step guide for new developers">
      {loading && <div className="flex justify-center py-16"><Spinner size="lg" /></div>}
      {error && <ErrorMessage message={error} />}

      {!loading && doc && !doc.onboarding_guide && (
        <EmptyState icon={Map} title="No onboarding guide yet" description="Run an analysis to generate a developer onboarding guide." />
      )}

      {doc?.onboarding_guide && (
        <div className="animate-fade-in max-w-3xl">
          <Card className="p-8">
            <div className="prose-like space-y-4">
              {doc.onboarding_guide.split('\n').map((line, i) => {
                if (line.startsWith('# ')) return <h1 key={i} className="text-2xl font-bold text-text mt-6 mb-3">{line.slice(2)}</h1>
                if (line.startsWith('## ')) return <h2 key={i} className="text-lg font-semibold text-text mt-5 mb-2 text-accent">{line.slice(3)}</h2>
                if (line.startsWith('### ')) return <h3 key={i} className="text-base font-semibold text-text mt-4 mb-1">{line.slice(4)}</h3>
                if (line.startsWith('- ') || line.startsWith('* ')) {
                  return (
                    <div key={i} className="flex items-start gap-2 text-sm text-muted">
                      <span className="text-accent mt-1 shrink-0">•</span>
                      <span>{line.slice(2)}</span>
                    </div>
                  )
                }
                if (line.match(/^\d+\. /)) {
                  const [num, ...rest] = line.split('. ')
                  return (
                    <div key={i} className="flex items-start gap-3 text-sm text-muted">
                      <span className="text-accent font-mono shrink-0">{num}.</span>
                      <span>{rest.join('. ')}</span>
                    </div>
                  )
                }
                if (line.startsWith('```')) return <div key={i} className="font-mono text-xs bg-[#0D1117] border border-border rounded px-3 py-1 text-muted">{line}</div>
                if (!line.trim()) return <div key={i} className="h-2" />
                return <p key={i} className="text-sm text-muted leading-relaxed">{line}</p>
              })}
            </div>
          </Card>
        </div>
      )}
    </PageWrapper>
  )
}
