import api from './api'

// ─── Auth ────────────────────────────────────────────────────────────────────
export const authService = {
  login: (email, password) =>
    api.post('/auth/login', { email, password }).then(r => r.data),
  register: (email, username, password) =>
    api.post('/auth/register', { email, username, password }).then(r => r.data),
  logout: () => api.post('/auth/logout').then(r => r.data),
}

// ─── Projects ─────────────────────────────────────────────────────────────────
export const projectService = {
  list: () => api.get('/projects').then(r => r.data),
  get: (id) => api.get(`/projects/${id}`).then(r => r.data),
  create: (name, description) => api.post('/projects', { name, description }).then(r => r.data),
  delete: (id) => api.delete(`/projects/${id}`).then(r => r.data),
}

// ─── Repository ───────────────────────────────────────────────────────────────
export const repositoryService = {
  uploadGithub: (project_id, url) =>
    api.post('/repositories/github', { project_id, url }).then(r => r.data),

  uploadZip: (project_id, file, onProgress) => {
    const form = new FormData()
    form.append('project_id', project_id)
    form.append('file', file)
    return api.post('/repositories/zip', form, {
      headers: { 'Content-Type': 'multipart/form-data' },
      onUploadProgress: (e) => {
        if (onProgress && e.total) onProgress(Math.round((e.loaded * 100) / e.total))
      },
    }).then(r => r.data)
  },
}

// ─── Analysis ─────────────────────────────────────────────────────────────────
export const analysisService = {
  run: (project_id) => api.post(`/analysis/${project_id}/run`).then(r => r.data),
  get: (project_id) => api.get(`/analysis/${project_id}`).then(r => r.data),
}

// ─── Documentation ────────────────────────────────────────────────────────────
export const documentationService = {
  get: (project_id) => api.get(`/documentation/${project_id}`).then(r => r.data),
}

// ─── Diagrams ─────────────────────────────────────────────────────────────────
export const diagramService = {
  getAll: (project_id) => api.get(`/diagrams/${project_id}`).then(r => r.data),
}

// ─── API Docs ─────────────────────────────────────────────────────────────────
export const apiDocService = {
  getAll: (project_id) => api.get(`/apidocs/${project_id}`).then(r => r.data),
}

// ─── Test Cases ───────────────────────────────────────────────────────────────
export const testCaseService = {
  getAll: (project_id) => api.get(`/testcases/${project_id}`).then(r => r.data),
}

// ─── Code Explanations ────────────────────────────────────────────────────────
export const explanationService = {
  getAll: (project_id) => api.get(`/explanations/${project_id}`).then(r => r.data),
}

// ─── Export ───────────────────────────────────────────────────────────────────
export const exportService = {
  pdf: (project_id) =>
    api.get(`/export/${project_id}/pdf`, { responseType: 'blob' }).then(r => r.data),
  markdown: (project_id) =>
    api.get(`/export/${project_id}/markdown`, { responseType: 'blob' }).then(r => r.data),
}
