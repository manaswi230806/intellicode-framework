import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { projectService } from '../../services'
import { Spinner } from '../common'
import { CheckCircle, XCircle, Clock, Zap } from 'lucide-react'

const STEPS = [
  'Ingesting source code',
  'Running static analysis',
  'Building knowledge graph',
  'Generating embeddings',
  'Writing documentation',
  'Creating UML diagrams',
  'Documenting API endpoints',
  'Generating test cases',
  'Explaining code',
  'Finalizing report',
]

export function AnalysisProgress({ projectId }) {
  const [project, setProject] = useState(null)
  const [step, setStep] = useState(0)
  const navigate = useNavigate()

  useEffect(() => {
    let stepInterval = setInterval(() => {
      setStep(s => Math.min(s + 1, STEPS.length - 1))
    }, 4000)

    const poll = setInterval(async () => {
      try {
        const p = await projectService.get(projectId)
        setProject(p)
        if (p.status === 'complete') {
          clearInterval(poll)
          clearInterval(stepInterval)
          setTimeout(() => navigate(`/project/${projectId}/overview`), 1500)
        } else if (p.status === 'failed') {
          clearInterval(poll)
          clearInterval(stepInterval)
        }
      } catch { /* ignore */ }
    }, 3000)

    return () => { clearInterval(poll); clearInterval(stepInterval) }
  }, [projectId, navigate])

  const status = project?.status || 'processing'

  return (
    <div className="max-w-lg mx-auto py-16">
      <div className="text-center mb-10">
        {status === 'processing' && (
          <div className="w-16 h-16 mx-auto mb-5 rounded-full bg-accent/10 border border-accent/30 flex items-center justify-center">
            <Zap className="w-8 h-8 text-accent animate-pulse" />
          </div>
        )}
        {status === 'complete' && (
          <div className="w-16 h-16 mx-auto mb-5 rounded-full bg-green-900/20 border border-green-800/50 flex items-center justify-center">
            <CheckCircle className="w-8 h-8 text-[#3FB950]" />
          </div>
        )}
        {status === 'failed' && (
          <div className="w-16 h-16 mx-auto mb-5 rounded-full bg-red-900/20 border border-red-800/50 flex items-center justify-center">
            <XCircle className="w-8 h-8 text-[#F85149]" />
          </div>
        )}
        <h2 className="text-2xl font-bold text-text">
          {status === 'processing' && 'Analyzing Codebase…'}
          {status === 'complete' && 'Analysis Complete!'}
          {status === 'failed' && 'Analysis Failed'}
        </h2>
        <p className="text-muted mt-2 text-sm">
          {status === 'processing' && 'IntelliCode AI is reading and understanding your project'}
          {status === 'complete' && 'Redirecting you to your report…'}
          {status === 'failed' && 'Something went wrong. Please try again.'}
        </p>
      </div>

      {status === 'processing' && (
        <div className="space-y-3">
          {STEPS.map((s, i) => (
            <div key={i} className={`flex items-center gap-3 p-3 rounded-lg transition-all duration-500 ${i === step ? 'bg-accent/10 border border-accent/30' : i < step ? 'opacity-50' : 'opacity-20'}`}>
              <div className="w-5 h-5 shrink-0">
                {i < step ? <CheckCircle className="w-5 h-5 text-[#3FB950]" /> :
                 i === step ? <Spinner size="sm" /> :
                 <Clock className="w-5 h-5 text-muted" />}
              </div>
              <span className={`text-sm ${i === step ? 'text-text font-medium' : 'text-muted'}`}>{s}</span>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
