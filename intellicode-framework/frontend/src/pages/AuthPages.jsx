import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { Button, ErrorMessage } from '../components/common'
import { Cpu } from 'lucide-react'

function AuthLayout({ title, subtitle, children }) {
  return (
    <div className="min-h-screen bg-bg flex items-center justify-center px-4">
      <div className="w-full max-w-md">
        <div className="flex items-center gap-2.5 justify-center mb-8">
          <div className="w-9 h-9 rounded-lg bg-accent/20 border border-accent/30 flex items-center justify-center">
            <Cpu className="w-5 h-5 text-accent" />
          </div>
          <span className="font-bold text-lg text-text">IntelliCode Framework</span>
        </div>
        <div className="bg-card border border-border rounded-2xl p-8">
          <h1 className="text-2xl font-bold text-text mb-1">{title}</h1>
          <p className="text-muted text-sm mb-7">{subtitle}</p>
          {children}
        </div>
      </div>
    </div>
  )
}

export function LoginPage() {
  const { login } = useAuth()
  const navigate = useNavigate()
  const [form, setForm] = useState({ email: '', password: '' })
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      await login(form.email, form.password)
      navigate('/dashboard')
    } catch (err) {
      setError(err.response?.data?.detail || 'Login failed. Check your credentials.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <AuthLayout title="Welcome back" subtitle="Sign in to your IntelliCode account">
      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label className="block text-sm text-muted mb-1.5">Email</label>
          <input
            type="email" required
            value={form.email}
            onChange={e => setForm(f => ({ ...f, email: e.target.value }))}
            className="input-field"
            placeholder="you@example.com"
          />
        </div>
        <div>
          <label className="block text-sm text-muted mb-1.5">Password</label>
          <input
            type="password" required
            value={form.password}
            onChange={e => setForm(f => ({ ...f, password: e.target.value }))}
            className="input-field"
            placeholder="••••••••"
          />
        </div>
        {error && <ErrorMessage message={error} />}
        <Button type="submit" loading={loading} className="w-full mt-2">
          Sign In
        </Button>
      </form>
      <p className="text-center text-sm text-muted mt-6">
        Don't have an account?{' '}
        <Link to="/register" className="text-accent hover:underline">Create one</Link>
      </p>
    </AuthLayout>
  )
}

export function RegisterPage() {
  const { register } = useAuth()
  const navigate = useNavigate()
  const [form, setForm] = useState({ email: '', username: '', password: '' })
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      await register(form.email, form.username, form.password)
      navigate('/dashboard')
    } catch (err) {
      setError(err.response?.data?.detail || 'Registration failed.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <AuthLayout title="Create your account" subtitle="Start analyzing codebases with AI">
      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label className="block text-sm text-muted mb-1.5">Email</label>
          <input type="email" required value={form.email}
            onChange={e => setForm(f => ({ ...f, email: e.target.value }))}
            className="input-field" placeholder="you@example.com" />
        </div>
        <div>
          <label className="block text-sm text-muted mb-1.5">Username</label>
          <input type="text" required value={form.username}
            onChange={e => setForm(f => ({ ...f, username: e.target.value }))}
            className="input-field" placeholder="devhero" />
        </div>
        <div>
          <label className="block text-sm text-muted mb-1.5">Password</label>
          <input type="password" required minLength={8} value={form.password}
            onChange={e => setForm(f => ({ ...f, password: e.target.value }))}
            className="input-field" placeholder="Min. 8 characters" />
        </div>
        {error && <ErrorMessage message={error} />}
        <Button type="submit" loading={loading} className="w-full mt-2">
          Create Account
        </Button>
      </form>
      <p className="text-center text-sm text-muted mt-6">
        Already have an account?{' '}
        <Link to="/login" className="text-accent hover:underline">Sign in</Link>
      </p>
    </AuthLayout>
  )
}
