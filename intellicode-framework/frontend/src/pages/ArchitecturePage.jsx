import { useParams } from 'react-router-dom'
import { PageWrapper } from '../components/layout'
import { Card, Spinner, ErrorMessage } from '../components/common'
import { useFetch } from '../hooks'
import { documentationService } from '../services'

export default function ArchitecturePage() {
  const { projectId } = useParams()
  const id = parseInt(projectId)
  const { data: doc, loading, error } = useFetch(() => documentationService.get(id), [id])

  return (
    <PageWrapper projectId={id} title="Architecture" subtitle="System design and layer breakdown">
      {loading && <div className="flex justify-center py-16"><Spinner size="lg" /></div>}
      {error && <ErrorMessage message={error} />}
      {doc && (
        <div className="space-y-6 animate-fade-in">
          <Card className="p-6">
            <h3 className="font-semibold text-text mb-4">Architecture Summary</h3>
            <div className="whitespace-pre-wrap text-sm text-muted leading-relaxed">
              {doc.architecture_summary || 'No architecture summary generated.'}
            </div>
          </Card>
        </div>
      )}
    </PageWrapper>
  )
}
