import { Link } from 'react-router-dom'
import { Cpu, GitBranch, FileCode2, Network, TestTube2, BookOpen, ArrowRight, Zap, Shield, Globe } from 'lucide-react'

const FEATURES = [
  { icon: Network, title: 'Architecture Analysis', desc: 'Automatically detects patterns, layers, and system architecture.' },
  { icon: GitBranch, title: 'UML Diagrams', desc: 'Generates class, sequence, and component diagrams via Mermaid.js.' },
  { icon: FileCode2, title: 'API Documentation', desc: 'Discovers and documents every API endpoint with schemas.' },
  { icon: TestTube2, title: 'Test Cases', desc: 'Suggests unit, integration, and edge case tests automatically.' },
  { icon: BookOpen, title: 'Code Explanations', desc: 'Plain-English explanations of files, classes, and functions.' },
  { icon: Zap, title: 'Onboarding Guides', desc: 'Step-by-step setup guides tailored to each project.' },
]

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-bg text-text">
      {/* Navbar */}
      <nav className="border-b border-border px-8 py-4 flex items-center justify-between">
        <div className="flex items-center gap-2.5">
          <div className="w-8 h-8 rounded-lg bg-accent/20 border border-accent/30 flex items-center justify-center">
            <Cpu className="w-4 h-4 text-accent" />
          </div>
          <span className="font-bold text-text">IntelliCode Framework</span>
        </div>
        <div className="flex items-center gap-3">
          <Link to="/login" className="text-sm text-muted hover:text-text transition-colors px-4 py-2">Sign In</Link>
          <Link to="/register" className="btn-primary text-sm px-5 py-2 rounded-lg font-semibold bg-accent text-[#0D1117] hover:bg-blue-400 transition-colors">
            Get Started
          </Link>
        </div>
      </nav>

      {/* Hero */}
      <section className="px-8 py-24 text-center max-w-4xl mx-auto">
        <div className="inline-flex items-center gap-2 px-3 py-1.5 bg-accent/10 border border-accent/30 rounded-full text-accent text-xs font-medium mb-8">
          <Zap className="w-3 h-3" /> 
        </div>
        <h1 className="text-5xl md:text-6xl font-black text-text mb-6 leading-tight">
          Understand any codebase
          <span className="text-accent block">in minutes, not days</span>
        </h1>
        <p className="text-xl text-muted mb-10 max-w-2xl mx-auto">
          IntelliCode Framework analyzes GitHub repositories and ZIP archives, then generates complete documentation, diagrams, API docs, test cases, and onboarding guides — automatically.
        </p>
        <div className="flex items-center justify-center gap-4">
          <Link to="/register" className="inline-flex items-center gap-2 bg-accent text-[#0D1117] font-semibold px-8 py-3.5 rounded-xl hover:bg-blue-400 transition-colors text-base">
            Start Analyzing Free <ArrowRight className="w-4 h-4" />
          </Link>
          <Link to="/login" className="inline-flex items-center gap-2 bg-card border border-border text-text px-8 py-3.5 rounded-xl hover:bg-border transition-colors text-base">
            Sign In
          </Link>
        </div>
      </section>

      {/* How it works */}
      <section className="border-t border-border py-20 px-8">
        <div className="max-w-5xl mx-auto">
          <h2 className="text-3xl font-bold text-center mb-3">How it works</h2>
          <p className="text-muted text-center mb-12">Three steps to full codebase understanding</p>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {[
              { step: '01', title: 'Upload Your Repo', desc: 'Paste a GitHub URL or upload a ZIP archive of your project.' },
              { step: '02', title: 'AI Analyzes Everything', desc: 'Our pipeline scans code, builds a knowledge graph, and generates embeddings.' },
              { step: '03', title: 'Explore Your Report', desc: 'View docs, diagrams, API references, tests, and explanations in your dashboard.' },
            ].map(({ step, title, desc }) => (
              <div key={step} className="bg-card border border-border rounded-xl p-6 relative">
                <div className="text-5xl font-black text-border mb-4">{step}</div>
                <h3 className="font-bold text-text mb-2">{title}</h3>
                <p className="text-muted text-sm">{desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="py-20 px-8 bg-card/30">
        <div className="max-w-5xl mx-auto">
          <h2 className="text-3xl font-bold text-center mb-3">Everything you need</h2>
          <p className="text-muted text-center mb-12">One analysis, seven types of output</p>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
            {FEATURES.map(({ icon: Icon, title, desc }) => (
              <div key={title} className="bg-card border border-border rounded-xl p-5 hover:border-accent/50 transition-colors">
                <div className="w-9 h-9 rounded-lg bg-accent/10 border border-accent/20 flex items-center justify-center mb-4">
                  <Icon className="w-5 h-5 text-accent" />
                </div>
                <h3 className="font-semibold text-text mb-1.5">{title}</h3>
                <p className="text-muted text-sm">{desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="border-t border-border py-20 px-8 text-center">
        <h2 className="text-3xl font-bold mb-4">Ready to understand your codebase?</h2>
        <p className="text-muted mb-8">Join developers using IntelliCode to onboard faster and ship with confidence.</p>
        <Link to="/register" className="inline-flex items-center gap-2 bg-accent text-[#0D1117] font-semibold px-8 py-3.5 rounded-xl hover:bg-blue-400 transition-colors">
          Get Started — It's Free <ArrowRight className="w-4 h-4" />
        </Link>
      </section>

      <footer className="border-t border-border px-8 py-6 text-center text-muted text-sm">
        © 2024 IntelliCode Framework · Final Year B.Tech Project
      </footer>
    </div>
  )
}
