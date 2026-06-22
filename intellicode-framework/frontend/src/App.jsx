import { Routes, Route, Navigate, useLocation } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'
import { AuthProvider, useAuth } from './context/AuthContext'
import { Spinner } from './components/common'

// Pages
import LandingPage from './pages/LandingPage'
import { LoginPage, RegisterPage } from './pages/AuthPages'
import DashboardPage from './pages/DashboardPage'
import UploadPage from './pages/UploadPage'
import { ProgressPage } from './pages/ProgressPage'
import OverviewPage from './pages/OverviewPage'
import ArchitecturePage from './pages/ArchitecturePage'
import DiagramsPage from './pages/DiagramsPage'
import APIDocsPage from './pages/APIDocsPage'
import TestCasesPage from './pages/TestCasesPage'
import ExplanationsPage from './pages/ExplanationsPage'
import OnboardingPage from './pages/OnboardingPage'
import { ProfilePage, SettingsPage } from './pages/ProfileSettingsPages'

// Auth guard
function RequireAuth({ children }) {
  const { isAuthenticated, loading } = useAuth()
  const location = useLocation()

  if (loading) {
    return (
      <div className="min-h-screen bg-bg flex items-center justify-center">
        <Spinner size="lg" />
      </div>
    )
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" state={{ from: location }} replace />
  }

  return children
}

// Redirect authenticated users away from auth pages
function RedirectIfAuth({ children }) {
  const { isAuthenticated, loading } = useAuth()
  if (loading) return null
  if (isAuthenticated) return <Navigate to="/dashboard" replace />
  return children
}

function AppRoutes() {
  return (
    <>
      <Toaster
        position="top-right"
        toastOptions={{
          style: {
            background: '#161B22',
            color: '#F0F6FC',
            border: '1px solid #21262D',
            borderRadius: '10px',
            fontSize: '14px',
          },
          success: { iconTheme: { primary: '#3FB950', secondary: '#161B22' } },
          error: { iconTheme: { primary: '#F85149', secondary: '#161B22' } },
        }}
      />
      <Routes>
        {/* Public */}
        <Route path="/" element={<LandingPage />} />
        <Route path="/login" element={<RedirectIfAuth><LoginPage /></RedirectIfAuth>} />
        <Route path="/register" element={<RedirectIfAuth><RegisterPage /></RedirectIfAuth>} />

        {/* Protected */}
        <Route path="/dashboard" element={<RequireAuth><DashboardPage /></RequireAuth>} />
        <Route path="/upload" element={<RequireAuth><UploadPage /></RequireAuth>} />
        <Route path="/profile" element={<RequireAuth><ProfilePage /></RequireAuth>} />
        <Route path="/settings" element={<RequireAuth><SettingsPage /></RequireAuth>} />

        {/* Project routes */}
        <Route path="/project/:projectId/progress" element={<RequireAuth><ProgressPage /></RequireAuth>} />
        <Route path="/project/:projectId/overview" element={<RequireAuth><OverviewPage /></RequireAuth>} />
        <Route path="/project/:projectId/architecture" element={<RequireAuth><ArchitecturePage /></RequireAuth>} />
        <Route path="/project/:projectId/diagrams" element={<RequireAuth><DiagramsPage /></RequireAuth>} />
        <Route path="/project/:projectId/api-docs" element={<RequireAuth><APIDocsPage /></RequireAuth>} />
        <Route path="/project/:projectId/tests" element={<RequireAuth><TestCasesPage /></RequireAuth>} />
        <Route path="/project/:projectId/explanations" element={<RequireAuth><ExplanationsPage /></RequireAuth>} />
        <Route path="/project/:projectId/onboarding" element={<RequireAuth><OnboardingPage /></RequireAuth>} />

        {/* Fallback */}
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </>
  )
}

export default function App() {
  return (
    <AuthProvider>
      <AppRoutes />
    </AuthProvider>
  )
}
