import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { PageWrapper } from '../components/layout'
import { Card, Button, Badge, Spinner, EmptyState, ErrorMessage } from '../components/common'
import { useFetch } from '../hooks'
import { projectService } from '../services'
import { formatDate, STATUS_COLORS, STATUS_LABELS } from '../utils'
import { Plus, GitBranch, Trash2, ArrowRight, FolderOpen, Cpu } from 'lucide-react'
import toast from 'react-hot-toast'

export default function DashboardPage() {
  const { data: projects, loading, error, refetch } = useFetch(() => projectService.list())
  const [deleting, setDeleting] = useState(null)
  const navigate = useNavigate()

  const handleDelete = async (e, id, name) => {
    e.stopPropagation()
    e.preventDefault()
    if (!confirm(`Delete project "${name}"?`)) return
    setDeleting(id)
    try {
      await projectService.delete(id)
      toast.success('Project deleted')
      refetch()
    } catch {
      toast.error('Failed to delete project')
    } finally {
      setDeleting(null)
    }
  }

  return (
    <PageWrapper
      title="Dashboard"
      subtitle="Your AI-analyzed codebases"
      action={
        <Link to="/upload">
          <Button className="gap-2">
            <Plus className="w-4 h-4" /> New Analysis
          </Button>
        </Link>
      }
    >
      {/* Stats Row */}
      {projects && (
        <div className="grid grid-cols-3 gap-4 mb-8">
          {[
            { label: 'Total Projects', value: projects.length, icon: FolderOpen, color: 'text-accent' },
            { label: 'Completed', value: projects.filter(p => p.status === 'complete').length, icon: Cpu, color: 'text-[#3FB950]' },
            { label: 'Processing', value: projects.filter(p => p.status === 'processing').length, icon: GitBranch, color: 'text-[#D29922]' },
          ].map(({ label, value, icon: Icon, color }) => (
            <Card key={label} className="p-5 flex items-center gap-4">
              <div className={`w-10 h-10 rounded-lg bg-card border border-border flex items-center justify-center ${color}`}>
                <Icon className="w-5 h-5" />
              </div>
              <div>
                <div className="text-2xl font-bold text-text">{value}</div>
                <div className="text-xs text-muted">{label}</div>
              </div>
            </Card>
          ))}
        </div>
      )}

      {/* Project list */}
      {loading && (
        <div className="flex items-center justify-center py-16">
          <Spinner size="lg" />
        </div>
      )}
      {error && <ErrorMessage message={error} />}
      {!loading && projects?.length === 0 && (
        <EmptyState
          icon={GitBranch}
          title="No projects yet"
          description="Upload a GitHub repository or ZIP file to start your first AI analysis."
          action={<Link to="/upload"><Button><Plus className="w-4 h-4" /> New Analysis</Button></Link>}
        />
      )}
      {!loading && projects?.length > 0 && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {projects.map(project => (
            <Card
              key={project.id}
              className="p-5 cursor-pointer hover:border-accent/50 transition-colors group"
              onClick={() => project.status === 'complete'
                ? navigate(`/project/${project.id}/overview`)
                : navigate(`/project/${project.id}/progress`)}
            >
              <div className="flex items-start justify-between mb-3">
                <div className="w-8 h-8 rounded-lg bg-accent/10 border border-accent/20 flex items-center justify-center">
                  <GitBranch className="w-4 h-4 text-accent" />
                </div>
                <div className="flex items-center gap-2">
                  <Badge variant={
                    project.status === 'complete' ? 'green' :
                    project.status === 'processing' ? 'yellow' :
                    project.status === 'failed' ? 'red' : 'gray'
                  }>
                    {project.status === 'processing' && <Spinner size="sm" />}
                    {STATUS_LABELS[project.status]}
                  </Badge>
                  <button
                    onClick={e => handleDelete(e, project.id, project.name)}
                    className="opacity-0 group-hover:opacity-100 p-1.5 rounded hover:bg-red-900/20 text-muted hover:text-danger transition-all"
                  >
                    {deleting === project.id ? <Spinner size="sm" /> : <Trash2 className="w-3.5 h-3.5" />}
                  </button>
                </div>
              </div>
              <h3 className="font-semibold text-text mb-1 group-hover:text-accent transition-colors">{project.name}</h3>
              <p className="text-muted text-sm mb-4 line-clamp-2">{project.description || 'No description'}</p>
              <div className="flex items-center justify-between text-xs text-muted">
                <span>Created {formatDate(project.created_at)}</span>
                <ArrowRight className="w-3.5 h-3.5 opacity-0 group-hover:opacity-100 text-accent transition-all" />
              </div>
            </Card>
          ))}
        </div>
      )}
    </PageWrapper>
  )
}
