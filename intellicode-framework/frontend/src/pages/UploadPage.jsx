import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { PageWrapper } from '../components/layout'
import { Button, Card, ErrorMessage } from '../components/common'
import { projectService, repositoryService, analysisService } from '../services'
import { GitBranch, Upload, Link as LinkIcon, ArrowRight } from 'lucide-react'
import toast from 'react-hot-toast'

export default function UploadPage() {
  const navigate = useNavigate()
  const [step, setStep] = useState(1) // 1=project info, 2=upload source
  const [project, setProject] = useState(null)
  const [form, setForm] = useState({ name: '', description: '' })
  const [uploadType, setUploadType] = useState('github') // 'github' | 'zip'
  const [githubUrl, setGithubUrl] = useState('')
  const [zipFile, setZipFile] = useState(null)
  const [progress, setProgress] = useState(0)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleCreateProject = async (e) => {
    e.preventDefault()
    if (!form.name.trim()) return
    setLoading(true)
    setError('')
    try {
      const p = await projectService.create(form.name, form.description)
      setProject(p)
      setStep(2)
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to create project')
    } finally {
      setLoading(false)
    }
  }

  const handleUploadAndAnalyze = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      // Upload source
      if (uploadType === 'github') {
        if (!githubUrl.includes('github.com')) throw new Error('Please enter a valid GitHub URL')
        await repositoryService.uploadGithub(project.id, githubUrl)
      } else {
        if (!zipFile) throw new Error('Please select a ZIP file')
        await repositoryService.uploadZip(project.id, zipFile, setProgress)
      }
      // Trigger analysis
      await analysisService.run(project.id)
      toast.success('Analysis started!')
      navigate(`/project/${project.id}/progress`)
    } catch (err) {
      setError(err.response?.data?.detail || err.message || 'Upload failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <PageWrapper title="New Analysis" subtitle="Analyze a codebase with IntelliCode AI">
      <div className="max-w-2xl mx-auto">
        {/* Step indicator */}
        <div className="flex items-center gap-3 mb-8">
          {[1, 2].map(n => (
            <div key={n} className="flex items-center gap-2">
              <div className={`w-8 h-8 rounded-full flex items-center justify-center text-sm font-bold transition-all ${
                step >= n ? 'bg-accent text-[#0D1117]' : 'bg-card border border-border text-muted'}`}>
                {n}
              </div>
              <span className={`text-sm ${step >= n ? 'text-text' : 'text-muted'}`}>
                {n === 1 ? 'Project Details' : 'Upload Source'}
              </span>
              {n < 2 && <ArrowRight className="w-4 h-4 text-muted mx-1" />}
            </div>
          ))}
        </div>

        {/* Step 1 */}
        {step === 1 && (
          <Card className="p-8">
            <h2 className="text-lg font-semibold mb-6">Project Information</h2>
            <form onSubmit={handleCreateProject} className="space-y-5">
              <div>
                <label className="block text-sm text-muted mb-1.5">Project Name <span className="text-danger">*</span></label>
                <input
                  type="text" required
                  value={form.name}
                  onChange={e => setForm(f => ({ ...f, name: e.target.value }))}
                  className="input-field"
                  placeholder="e.g. my-ecommerce-api"
                />
              </div>
              <div>
                <label className="block text-sm text-muted mb-1.5">Description <span className="text-muted text-xs">(optional)</span></label>
                <textarea
                  rows={3}
                  value={form.description}
                  onChange={e => setForm(f => ({ ...f, description: e.target.value }))}
                  className="input-field resize-none"
                  placeholder="Brief description of the project…"
                />
              </div>
              {error && <ErrorMessage message={error} />}
              <Button type="submit" loading={loading} className="w-full">
                Continue <ArrowRight className="w-4 h-4" />
              </Button>
            </form>
          </Card>
        )}

        {/* Step 2 */}
        {step === 2 && (
          <Card className="p-8">
            <h2 className="text-lg font-semibold mb-6">Upload Source Code</h2>
            {/* Toggle */}
            <div className="flex gap-3 mb-7">
              {[
                { id: 'github', icon: GitBranch, label: 'GitHub URL' },
                { id: 'zip', icon: Upload, label: 'ZIP File' },
              ].map(({ id, icon: Icon, label }) => (
                <button key={id} onClick={() => setUploadType(id)}
                  className={`flex-1 flex items-center justify-center gap-2 py-3 px-4 rounded-xl border text-sm font-medium transition-all ${
                    uploadType === id ? 'border-accent bg-accent/10 text-accent' : 'border-border text-muted hover:border-muted'}`}>
                  <Icon className="w-4 h-4" /> {label}
                </button>
              ))}
            </div>

            <form onSubmit={handleUploadAndAnalyze} className="space-y-5">
              {uploadType === 'github' ? (
                <div>
                  <label className="block text-sm text-muted mb-1.5">GitHub Repository URL</label>
                  <div className="relative">
                    <LinkIcon className="absolute left-3.5 top-1/2 -translate-y-1/2 w-4 h-4 text-muted" />
                    <input
                      type="url"
                      value={githubUrl}
                      onChange={e => setGithubUrl(e.target.value)}
                      className="input-field pl-10"
                      placeholder="https://github.com/username/repo"
                    />
                  </div>
                </div>
              ) : (
                <div>
                  <label className="block text-sm text-muted mb-1.5">ZIP Archive</label>
                  <div
                    className="border-2 border-dashed border-border rounded-xl p-8 text-center hover:border-accent/50 transition-colors cursor-pointer"
                    onClick={() => document.getElementById('zip-input').click()}
                  >
                    <Upload className="w-10 h-10 text-muted mx-auto mb-3" />
                    <p className="text-text font-medium mb-1">
                      {zipFile ? zipFile.name : 'Click to upload ZIP file'}
                    </p>
                    <p className="text-muted text-sm">Max 100MB</p>
                    <input id="zip-input" type="file" accept=".zip" className="hidden"
                      onChange={e => setZipFile(e.target.files[0])} />
                  </div>
                  {progress > 0 && progress < 100 && (
                    <div className="mt-3">
                      <div className="flex justify-between text-xs text-muted mb-1">
                        <span>Uploading…</span><span>{progress}%</span>
                      </div>
                      <div className="w-full h-1.5 bg-border rounded-full overflow-hidden">
                        <div className="h-full bg-accent rounded-full transition-all" style={{ width: `${progress}%` }} />
                      </div>
                    </div>
                  )}
                </div>
              )}

              {error && <ErrorMessage message={error} />}

              <div className="flex gap-3 pt-2">
                <Button variant="secondary" onClick={() => setStep(1)} type="button">Back</Button>
                <Button type="submit" loading={loading} className="flex-1">
                  <GitBranch className="w-4 h-4" /> Start AI Analysis
                </Button>
              </div>
            </form>
          </Card>
        )}
      </div>
    </PageWrapper>
  )
}
