import { useParams } from 'react-router-dom'
import { PageWrapper } from '../components/layout'
import { Card, Spinner, ErrorMessage, Badge, Button } from '../components/common'
import { useFetch } from '../hooks'
import { projectService, documentationService, analysisService, exportService } from '../services'
import { getLangColor, formatDateTime } from '../utils'
import { Download, FileCode2, GitBranch, Cpu, Layers } from 'lucide-react'
import { downloadBlob } from '../hooks'
import toast from 'react-hot-toast'
import { useState } from 'react'

export default function OverviewPage() {
  const { projectId } = useParams()
  const id = parseInt(projectId)
  const { data: project } = useFetch(() => projectService.get(id), [id])
  const { data: doc, loading, error } = useFetch(() => documentationService.get(id), [id])
  const { data: analysis } = useFetch(() => analysisService.get(id), [id])
  const [exporting, setExporting] = useState(false)

  const handleExport = async (type) => {
    setExporting(true)
    try {
      const blob = type === 'pdf'
        ? await exportService.pdf(id)
        : await exportService.markdown(id)
      downloadBlob(blob, `${project?.name || 'report'}.${type === 'pdf' ? 'pdf' : 'md'}`)
      toast.success(`${type.toUpperCase()} exported!`)
    } catch {
      toast.error('Export failed')
    } finally {
      setExporting(false)
    }
  }

  return (
    <PageWrapper
      projectId={id}
      title={project?.name || 'Project Overview'}
      subtitle={project ? formatDateTime(project.created_at) : ''}
      action={
        <div className="flex gap-2">
          <Button variant="secondary" size="sm" onClick={() => handleExport('markdown')} loading={exporting}>
            <Download className="w-3.5 h-3.5" /> Markdown
          </Button>
          <Button variant="secondary" size="sm" onClick={() => handleExport('pdf')} loading={exporting}>
            <Download className="w-3.5 h-3.5" /> PDF
          </Button>
        </div>
      }
    >
      {loading && <div className="flex justify-center py-16"><Spinner size="lg" /></div>}
      {error && <ErrorMessage message={error} />}

      {doc && analysis && (
        <div className="space-y-6 animate-fade-in">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {[
              { label: 'Total Files', value: analysis.file_count, icon: FileCode2 },
              { label: 'Frameworks', value: (analysis.detected_frameworks || []).length, icon: Layers },
              { label: 'Functions', value: (analysis.code_knowledge_graph?.nodes || []).filter(n => n.type === 'function').length, icon: GitBranch },
              { label: 'Languages', value: Object.keys(analysis.language_breakdown || {}).length, icon: Cpu },
            ].map(({ label, value, icon: Icon }) => (
              <Card key={label} className="p-4 flex items-center gap-3">
                <Icon className="w-5 h-5 text-accent shrink-0" />
                <div>
                  <div className="text-xl font-bold text-text">{value}</div>
                  <div className="text-xs text-muted">{label}</div>
                </div>
              </Card>
            ))}
          </div>

          {analysis.language_breakdown && Object.keys(analysis.language_breakdown).length > 0 && (
            <Card className="p-6">
              <h3 className="font-semibold text-text mb-4">Language Breakdown</h3>
              <div className="space-y-2.5">
                {Object.entries(analysis.language_breakdown)
                  .sort((a, b) => b[1] - a[1])
                  .map(([lang, count]) => {
                    const total = Object.values(analysis.language_breakdown).reduce((a, b) => a + b, 0)
                    const pct = Math.round((count / total) * 100)
                    return (
                      <div key={lang} className="flex items-center gap-3">
                        <div className="w-24 text-sm text-muted shrink-0">{lang}</div>
                        <div className="flex-1 h-2 bg-border rounded-full overflow-hidden">
                          <div className="h-full rounded-full" style={{ width: `${pct}%`, background: getLangColor(lang) }} />
                        </div>
                        <div className="text-xs text-muted w-20 text-right">{count} files ({pct}%)</div>
                      </div>
                    )
                  })}
              </div>
            </Card>
          )}

          {analysis.detected_frameworks?.length > 0 && (
            <Card className="p-6">
              <h3 className="font-semibold text-text mb-4">Detected Frameworks & Tools</h3>
              <div className="flex flex-wrap gap-2">
                {analysis.detected_frameworks.map(fw => (
                  <Badge key={fw} variant="blue">{fw}</Badge>
                ))}
              </div>
            </Card>
          )}

          <Card className="p-6">
            <h3 className="font-semibold text-text mb-4">Project Overview</h3>
            <p className="text-muted leading-relaxed whitespace-pre-wrap text-sm">{doc.project_overview || 'No overview generated.'}</p>
          </Card>

          {doc.module_explanations && Object.keys(doc.module_explanations).length > 0 && (
            <Card className="p-6">
              <h3 className="font-semibold text-text mb-4">Module Overview</h3>
              <div className="space-y-4">
                {Object.entries(doc.module_explanations).slice(0, 8).map(([file, explanation]) => (
                  <div key={file} className="border border-border rounded-lg p-4">
                    <div className="font-mono text-xs text-accent mb-2">{file}</div>
                    <p className="text-sm text-muted leading-relaxed">{explanation}</p>
                  </div>
                ))}
              </div>
            </Card>
          )}
        </div>
      )}
    </PageWrapper>
  )
}
