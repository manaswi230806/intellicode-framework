import { NavLink, Link } from 'react-router-dom'
import { clsx } from '../../utils'
import {
  GitBranch,
  FileCode2,
  Network,
  BookOpen,
  TestTube2,
  Blocks,
  Map,
  Settings,
  Cpu
} from 'lucide-react'

import TopNavbar from './TopNavbar'

const PROJECT_ITEMS = (id) => [
  { to: `/project/${id}/overview`, icon: Blocks, label: 'Overview' },
  { to: `/project/${id}/architecture`, icon: Network, label: 'Architecture' },
  { to: `/project/${id}/diagrams`, icon: GitBranch, label: 'UML Diagrams' },
  { to: `/project/${id}/api-docs`, icon: FileCode2, label: 'API Docs' },
  { to: `/project/${id}/tests`, icon: TestTube2, label: 'Test Cases' },
  { to: `/project/${id}/explanations`, icon: BookOpen, label: 'Code Explanations' },
  { to: `/project/${id}/onboarding`, icon: Map, label: 'Onboarding Guide' },
]

export function Sidebar({ projectId }) {
  return (
    <aside className="w-60 shrink-0 bg-card border-r border-border flex flex-col h-full">
      {/* Logo */}
      

      {/* Project Navigation */}
      <nav className="px-3 py-4 flex-1 overflow-y-auto">
        {projectId && (
          <>
            <div className="px-3 mb-2 text-xs font-semibold text-muted uppercase tracking-wider">
              Current Project
            </div>

            <div className="space-y-0.5">
              {PROJECT_ITEMS(projectId).map(
                ({ to, icon: Icon, label }) => (
                  <NavLink
                    key={to}
                    to={to}
                    className={({ isActive }) =>
                      clsx(
                        'flex items-center gap-3 px-3 py-2 rounded-lg text-sm transition-colors',
                        isActive
                          ? 'bg-accent/15 text-accent font-medium'
                          : 'text-muted hover:text-text hover:bg-border/60'
                      )
                    }
                  >
                    <Icon className="w-4 h-4 shrink-0" />
                    {label}
                  </NavLink>
                )
              )}
            </div>
          </>
        )}
      </nav>

      {/* Bottom Settings */}
      <div className="border-t border-border px-3 py-3">
        <NavLink
          to="/settings"
          className={({ isActive }) =>
            clsx(
              'flex items-center gap-3 px-3 py-2 rounded-lg text-sm transition-colors',
              isActive
                ? 'bg-accent/15 text-accent'
                : 'text-muted hover:text-text hover:bg-border/60'
            )
          }
        >
          <Settings className="w-4 h-4" />
          Settings
        </NavLink>
      </div>
    </aside>
  )
}

export function PageWrapper({
  children,
  title,
  subtitle,
  action,
  projectId
}) {
  return (
    <div className="h-screen bg-bg">
      <TopNavbar />

      <div className="flex h-[calc(100vh-64px)]">
        {/* Sidebar only on project pages */}
        {projectId && <Sidebar projectId={projectId} />}

        <main className="flex-1 overflow-y-auto">
          <div className="max-w-6xl mx-auto px-8 py-8">
            {(title || action) && (
              <div className="flex items-start justify-between mb-8">
                <div>
                  {title && (
                    <h1 className="text-2xl font-bold text-text">
                      {title}
                    </h1>
                  )}

                  {subtitle && (
                    <p className="text-muted mt-1">
                      {subtitle}
                    </p>
                  )}
                </div>

                {action && <div>{action}</div>}
              </div>
            )}

            {children}
          </div>
        </main>
      </div>
    </div>
  )
}