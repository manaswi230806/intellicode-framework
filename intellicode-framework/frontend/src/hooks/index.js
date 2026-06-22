import { useState, useEffect, useCallback } from 'react'

// Generic data fetcher
export function useFetch(fetchFn, deps = []) {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const load = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const result = await fetchFn()
      setData(result)
    } catch (e) {
      setError(e.response?.data?.detail || e.message || 'An error occurred')
    } finally {
      setLoading(false)
    }
  }, deps)

  useEffect(() => { load() }, [load])

  return { data, loading, error, refetch: load }
}

// Polling hook (for checking analysis status)
export function usePolling(fetchFn, interval = 3000, stopCondition = () => false) {
  const [data, setData] = useState(null)
  const [active, setActive] = useState(true)

  useEffect(() => {
    if (!active) return
    let cancelled = false

    const poll = async () => {
      try {
        const result = await fetchFn()
        if (!cancelled) {
          setData(result)
          if (stopCondition(result)) setActive(false)
        }
      } catch { /* ignore poll errors */ }
    }

    poll()
    const id = setInterval(poll, interval)
    return () => { cancelled = true; clearInterval(id) }
  }, [active, interval])

  return { data, stopPolling: () => setActive(false) }
}

// Download blob helper
export function downloadBlob(blob, filename) {
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = filename
  document.body.appendChild(a)
  a.click()
  a.remove()
  URL.revokeObjectURL(url)
}
