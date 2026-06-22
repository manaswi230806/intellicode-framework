import { useEffect, useRef, useState } from 'react'
import mermaid from 'mermaid'

mermaid.initialize({
  startOnLoad: false,
  theme: 'dark',
  themeVariables: {
    background: '#161B22',
    primaryColor: '#21262D',
    primaryTextColor: '#F0F6FC',
    primaryBorderColor: '#58A6FF',
    lineColor: '#8B949E',
    secondaryColor: '#21262D',
    tertiaryColor: '#0D1117',
    fontFamily: 'Inter, system-ui, sans-serif',
  },
})

let idCounter = 0

export function MermaidRenderer({ code, className = '' }) {
  const ref = useRef(null)
  const [error, setError] = useState(null)
  const [rendered, setRendered] = useState(false)

  useEffect(() => {
    if (!code || !ref.current) return
    setError(null)
    setRendered(false)

    const id = `mermaid-${++idCounter}`
    mermaid.render(id, code)
      .then(({ svg }) => {
        if (ref.current) {
          ref.current.innerHTML = svg
          setRendered(true)
        }
      })
      .catch(err => {
        setError(`Diagram render error: ${err.message}`)
      })
  }, [code])

  if (error) {
    return (
      <div className="p-4 bg-red-900/20 border border-red-800/50 rounded-lg text-sm text-[#F85149]">
        {error}
        <pre className="mt-2 text-xs text-muted overflow-x-auto">{code}</pre>
      </div>
    )
  }

  return (
    <div
      ref={ref}
      className={`mermaid-container overflow-x-auto p-4 bg-[#0D1117] border border-border rounded-xl ${className}`}
      style={{ minHeight: '200px' }}
    />
  )
}
