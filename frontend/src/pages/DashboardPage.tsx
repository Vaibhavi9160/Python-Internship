import { useCallback, useEffect, useMemo, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '../components/Button'
import { Input } from '../components/Input'
import { apiClient, getApiErrorMessage, Project, Task, TaskStatus } from '../services/api'
import { useAuthStore } from '../store'

const columns: Array<{ key: TaskStatus; label: string }> = [
  { key: 'todo', label: 'To do' }, { key: 'in_progress', label: 'In progress' }, { key: 'completed', label: 'Completed' },
]
type ProjectDraft = { name: string; description: string }
type TaskDraft = { title: string; description: string; status: TaskStatus }
const emptyProject: ProjectDraft = { name: '', description: '' }
const emptyTask: TaskDraft = { title: '', description: '', status: 'todo' }

export default function DashboardPage() {
  const navigate = useNavigate()
  const user = useAuthStore((state) => state.user)
  const logout = useAuthStore((state) => state.logout)
  const [projects, setProjects] = useState<Project[]>([])
  const [tasks, setTasks] = useState<Task[]>([])
  const [selectedProjectId, setSelectedProjectId] = useState<number | null>(null)
  const [projectDraft, setProjectDraft] = useState<ProjectDraft>(emptyProject)
  const [taskDraft, setTaskDraft] = useState<TaskDraft>(emptyTask)
  const [editingProject, setEditingProject] = useState<Project | null>(null)
  const [editingTask, setEditingTask] = useState<Task | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [isLoading, setIsLoading] = useState(true)
  const [isSaving, setIsSaving] = useState(false)

  const loadData = useCallback(async () => {
    setError(null); setIsLoading(true)
    try {
      const [projectList, taskList] = await Promise.all([apiClient.getProjects(), apiClient.getTasks()])
      setProjects(projectList); setTasks(taskList)
      setSelectedProjectId((current) => current && projectList.some((project) => project.id === current) ? current : projectList[0]?.id ?? null)
    } catch (err) { setError(getApiErrorMessage(err, 'Could not load your projects and tasks.')) }
    finally { setIsLoading(false) }
  }, [])
  useEffect(() => { void loadData() }, [loadData])

  const selectedProject = projects.find((project) => project.id === selectedProjectId) ?? null
  const canManage = selectedProject?.owner_id === user?.id
  const selectedTasks = useMemo(() => tasks.filter((task) => task.project_id === selectedProjectId), [tasks, selectedProjectId])
  const closeEditor = () => { setEditingProject(null); setEditingTask(null) }

  const createProject = async (event: React.FormEvent) => {
    event.preventDefault(); if (!projectDraft.name.trim()) return
    setIsSaving(true); setError(null)
    try {
      const project = await apiClient.createProject(projectDraft.name.trim(), projectDraft.description.trim() || undefined)
      setProjects((current) => [...current, project]); setSelectedProjectId(project.id); setProjectDraft(emptyProject)
    } catch (err) { setError(getApiErrorMessage(err, 'Could not create the project.')) }
    finally { setIsSaving(false) }
  }
  const saveProject = async (event: React.FormEvent) => {
    event.preventDefault(); if (!editingProject || !projectDraft.name.trim()) return
    setIsSaving(true); setError(null)
    try {
      const project = await apiClient.updateProject(editingProject.id, { name: projectDraft.name.trim(), description: projectDraft.description.trim() || null })
      setProjects((current) => current.map((item) => item.id === project.id ? project : item)); closeEditor(); setProjectDraft(emptyProject)
    } catch (err) { setError(getApiErrorMessage(err, 'Could not update the project.')) }
    finally { setIsSaving(false) }
  }
  const deleteProject = async (project: Project) => {
    if (!window.confirm(`Delete “${project.name}” and its tasks?`)) return
    setIsSaving(true); setError(null)
    try {
      await apiClient.deleteProject(project.id)
      const remaining = projects.filter((item) => item.id !== project.id)
      setProjects(remaining); setTasks((current) => current.filter((task) => task.project_id !== project.id))
      if (selectedProjectId === project.id) setSelectedProjectId(remaining[0]?.id ?? null)
    } catch (err) { setError(getApiErrorMessage(err, 'Could not delete the project.')) }
    finally { setIsSaving(false) }
  }
  const createTask = async (event: React.FormEvent) => {
    event.preventDefault(); if (!selectedProjectId || !taskDraft.title.trim()) return
    setIsSaving(true); setError(null)
    try {
      const task = await apiClient.createTask(taskDraft.title.trim(), selectedProjectId, taskDraft.description.trim() || undefined, taskDraft.status)
      setTasks((current) => [...current, task]); setTaskDraft(emptyTask)
    } catch (err) { setError(getApiErrorMessage(err, 'Could not create the task.')) }
    finally { setIsSaving(false) }
  }
  const saveTask = async (event: React.FormEvent) => {
    event.preventDefault(); if (!editingTask || !taskDraft.title.trim()) return
    setIsSaving(true); setError(null)
    try {
      const task = await apiClient.updateTask(editingTask.id, { title: taskDraft.title.trim(), description: taskDraft.description.trim() || null, status: taskDraft.status })
      setTasks((current) => current.map((item) => item.id === task.id ? task : item)); closeEditor(); setTaskDraft(emptyTask)
    } catch (err) { setError(getApiErrorMessage(err, 'Could not update the task.')) }
    finally { setIsSaving(false) }
  }
  const updateStatus = async (task: Task, status: TaskStatus) => {
    setError(null)
    try { const updated = await apiClient.updateTask(task.id, { status }); setTasks((current) => current.map((item) => item.id === updated.id ? updated : item)) }
    catch (err) { setError(getApiErrorMessage(err, 'Could not update the task status.')) }
  }
  const deleteTask = async (task: Task) => {
    if (!window.confirm(`Delete “${task.title}”?`)) return
    setIsSaving(true); setError(null)
    try { await apiClient.deleteTask(task.id); setTasks((current) => current.filter((item) => item.id !== task.id)) }
    catch (err) { setError(getApiErrorMessage(err, 'Could not delete the task.')) }
    finally { setIsSaving(false) }
  }
  const editProject = (project: Project) => { setEditingProject(project); setProjectDraft({ name: project.name, description: project.description ?? '' }) }
  const editTask = (task: Task) => { setEditingTask(task); setTaskDraft({ title: task.title, description: task.description ?? '', status: task.status }) }
  const handleLogout = () => { void apiClient.logout(); logout(); navigate('/login', { replace: true }) }

  return <div className="dashboard-shell">
    <header className="topbar"><div><p className="eyebrow">TaskFlow Pro</p><h1>Welcome, {user?.name ?? 'there'}</h1></div><Button variant="secondary" onClick={handleLogout}>Log out</Button></header>
    {error && <div className="alert-banner" role="alert"><span>{error}</span><button onClick={() => setError(null)} aria-label="Dismiss error">×</button></div>}
    <div className="dashboard-grid">
      <aside className="panel sidebar-panel"><div className="panel-header"><h2>Projects</h2><button className="text-button" onClick={() => void loadData()} disabled={isLoading}>Refresh</button></div>
        <form onSubmit={createProject} className="stack compact-form"><Input label="New project" value={projectDraft.name} onChange={(event) => setProjectDraft({ ...projectDraft, name: event.target.value })} required /><textarea aria-label="Project description" placeholder="Description (optional)" value={projectDraft.description} onChange={(event) => setProjectDraft({ ...projectDraft, description: event.target.value })} /><Button type="submit" isLoading={isSaving}>Create project</Button></form>
        {isLoading ? <p className="empty-state">Loading projects…</p> : <ul className="project-list">{projects.map((project) => <li key={project.id} className={`project-item ${selectedProjectId === project.id ? 'active' : ''}`}><button type="button" className="project-select" onClick={() => setSelectedProjectId(project.id)}><strong>{project.name}</strong>{project.owner_id !== user?.id && <small>Shared project</small>}</button>{project.owner_id === user?.id && <button className="icon-button" onClick={() => editProject(project)} aria-label={`Edit ${project.name}`}>✎</button>}</li>)}{!projects.length && <li className="empty-state">No projects yet. Create your first one above.</li>}</ul>}
      </aside>
      <main className="panel main-panel">{!selectedProject ? <div className="empty-view"><h2>Select or create a project</h2><p>Tasks will appear here in a simple board.</p></div> : <>
        <div className="panel-header project-heading"><div><p className="eyebrow">Project</p><h2>{selectedProject.name}</h2>{selectedProject.description && <p>{selectedProject.description}</p>}</div>{canManage && <div className="action-row"><Button variant="secondary" size="sm" onClick={() => editProject(selectedProject)}>Edit</Button><Button variant="danger" size="sm" onClick={() => void deleteProject(selectedProject)} isLoading={isSaving}>Delete</Button></div>}</div>
        {canManage ? <form onSubmit={createTask} className="task-create-form"><Input label="New task" value={taskDraft.title} onChange={(event) => setTaskDraft({ ...taskDraft, title: event.target.value })} required /><textarea aria-label="Task description" placeholder="Description (optional)" value={taskDraft.description} onChange={(event) => setTaskDraft({ ...taskDraft, description: event.target.value })} /><select aria-label="Task status" value={taskDraft.status} onChange={(event) => setTaskDraft({ ...taskDraft, status: event.target.value as TaskStatus })}><option value="todo">To do</option><option value="in_progress">In progress</option><option value="completed">Completed</option></select><Button type="submit" isLoading={isSaving}>Add task</Button></form> : <p className="read-only-note">This is a shared project. Only its owner can change it.</p>}
        <div className="kanban-board">{columns.map((column) => { const columnTasks = selectedTasks.filter((task) => task.status === column.key); return <section key={column.key} className="kanban-column"><h3>{column.label} <span>{columnTasks.length}</span></h3><div className="task-list">{columnTasks.map((task) => <article key={task.id} className="task-card"><div className="task-card-header"><strong>{task.title}</strong>{canManage && <div><button className="icon-button" onClick={() => editTask(task)} aria-label={`Edit ${task.title}`}>✎</button><button className="task-delete" onClick={() => void deleteTask(task)} aria-label={`Delete ${task.title}`}>×</button></div>}</div>{task.description && <p>{task.description}</p>}<select aria-label={`Status for ${task.title}`} value={task.status} disabled={!canManage} onChange={(event) => void updateStatus(task, event.target.value as TaskStatus)}><option value="todo">To do</option><option value="in_progress">In progress</option><option value="completed">Completed</option></select></article>)}{!columnTasks.length && <p className="empty-state small">No tasks</p>}</div></section> } )}</div>
      </>}</main>
    </div>
    {(editingProject || editingTask) && <div className="modal-backdrop" role="presentation"><form className="modal-card" onSubmit={editingProject ? saveProject : saveTask}><div className="panel-header"><h2>{editingProject ? 'Edit project' : 'Edit task'}</h2><button type="button" className="icon-button" onClick={closeEditor} aria-label="Close">×</button></div>{editingProject ? <><Input label="Project name" value={projectDraft.name} onChange={(event) => setProjectDraft({ ...projectDraft, name: event.target.value })} required /><label className="input-label">Description</label><textarea value={projectDraft.description} onChange={(event) => setProjectDraft({ ...projectDraft, description: event.target.value })} /></> : <><Input label="Task title" value={taskDraft.title} onChange={(event) => setTaskDraft({ ...taskDraft, title: event.target.value })} required /><label className="input-label">Description</label><textarea value={taskDraft.description} onChange={(event) => setTaskDraft({ ...taskDraft, description: event.target.value })} /><label className="input-label">Status</label><select value={taskDraft.status} onChange={(event) => setTaskDraft({ ...taskDraft, status: event.target.value as TaskStatus })}><option value="todo">To do</option><option value="in_progress">In progress</option><option value="completed">Completed</option></select></>}<div className="action-row"><Button type="button" variant="secondary" onClick={closeEditor}>Cancel</Button><Button type="submit" isLoading={isSaving}>Save changes</Button></div></form></div>}
  </div>
}
