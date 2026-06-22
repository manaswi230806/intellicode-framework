import { useAuth } from '../context/AuthContext'
import { PageWrapper } from '../components/layout'
import { Card, Button } from '../components/common'
import { formatDateTime } from '../utils'
import { useNavigate } from 'react-router-dom'
import { User, Mail, Calendar, LogOut, Key, Bell, Palette, Globe } from 'lucide-react'

export function ProfilePage() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => { logout(); navigate('/login') }

  return (
    <PageWrapper title="Profile" subtitle="Your account information">
      <div className="max-w-xl space-y-5">
        <Card className="p-6">
          <div className="flex items-center gap-4 mb-6">
            <div className="w-14 h-14 rounded-full bg-accent/20 border-2 border-accent/40 flex items-center justify-center">
              <span className="text-xl font-bold text-accent">
                {user?.username?.[0]?.toUpperCase() || 'U'}
              </span>
            </div>
            <div>
              <div className="font-bold text-lg text-text">{user?.username}</div>
              <div className="text-sm text-muted">{user?.email}</div>
            </div>
          </div>

          <div className="space-y-4">
            {[
              { icon: User, label: 'Username', value: user?.username },
              { icon: Mail, label: 'Email', value: user?.email },
              { icon: Calendar, label: 'Member Since', value: formatDateTime(user?.created_at) },
            ].map(({ icon: Icon, label, value }) => (
              <div key={label} className="flex items-center gap-3 p-3 bg-[#0D1117] rounded-lg border border-border">
                <Icon className="w-4 h-4 text-muted shrink-0" />
                <div>
                  <div className="text-xs text-muted">{label}</div>
                  <div className="text-sm text-text">{value || '—'}</div>
                </div>
              </div>
            ))}
          </div>
        </Card>

        <Card className="p-6">
          <h3 className="font-semibold text-text mb-4">Danger Zone</h3>
          <Button variant="danger" onClick={handleLogout} className="gap-2">
            <LogOut className="w-4 h-4" /> Sign Out
          </Button>
        </Card>
      </div>
    </PageWrapper>
  )
}

export function SettingsPage() {
  const { user } = useAuth()

  const sections = [
    {
      icon: Key,
      title: 'API Keys',
      description: 'Manage your Gemini API key and other integrations.',
      action: 'Configure',
    },
    {
      icon: Bell,
      title: 'Notifications',
      description: 'Control when and how you receive analysis notifications.',
      action: 'Manage',
    },
    {
      icon: Palette,
      title: 'Appearance',
      description: 'Customize the IntelliCode dashboard theme.',
      action: 'Customize',
    },
    {
      icon: Globe,
      title: 'GitHub Integration',
      description: 'Connect your GitHub account for private repository access.',
      action: 'Connect',
    },
  ]

  return (
    <PageWrapper title="Settings" subtitle="Application preferences and integrations">
      <div className="max-w-xl space-y-4">
        {sections.map(({ icon: Icon, title, description, action }) => (
          <Card key={title} className="p-5 flex items-center justify-between">
            <div className="flex items-start gap-4">
              <div className="w-9 h-9 rounded-lg bg-accent/10 border border-accent/20 flex items-center justify-center shrink-0">
                <Icon className="w-4 h-4 text-accent" />
              </div>
              <div>
                <div className="font-medium text-text">{title}</div>
                <div className="text-sm text-muted">{description}</div>
              </div>
            </div>
            <Button variant="secondary" size="sm">{action}</Button>
          </Card>
        ))}

        <Card className="p-5">
          <div className="text-xs text-muted">
            <div className="font-semibold text-text mb-2">IntelliCode Framework v1.0.0</div>
            <div>Research Project </div>
          </div>
        </Card>
      </div>
    </PageWrapper>
  )
}
