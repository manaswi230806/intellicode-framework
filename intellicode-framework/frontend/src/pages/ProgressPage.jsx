import { useParams } from 'react-router-dom'
import { PageWrapper } from '../components/layout'
import { AnalysisProgress } from '../components/analysis/AnalysisProgress'

export function ProgressPage() {
  const { projectId } = useParams()
  return (
    <PageWrapper title="Analyzing Codebase" subtitle="This usually takes 1–3 minutes">
      <AnalysisProgress projectId={parseInt(projectId)} />
    </PageWrapper>
  )
}
