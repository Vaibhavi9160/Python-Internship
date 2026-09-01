import { create } from 'zustand'
import { User, Project, Task } from '../services/api'

interface AuthStore {
  user: User | null
  isAuthenticated: boolean
  isLoading: boolean
  setUser: (user: User | null) => void
  setAuthenticated: (value: boolean) => void
  setLoading: (value: boolean) => void
  logout: () => void
}

export const useAuthStore = create<AuthStore>((set) => ({
  user: null,
  isAuthenticated: false,
  isLoading: false,

  setUser: (user) => set({ user, isAuthenticated: !!user }),
  setAuthenticated: (isAuthenticated) => set({ isAuthenticated }),
  setLoading: (isLoading) => set({ isLoading }),
  logout: () => set({ user: null, isAuthenticated: false }),
}))

interface ProjectsStore {
  projects: Project[]
  selectedProject: Project | null
  isLoading: boolean
  error: string | null
  setProjects: (projects: Project[]) => void
  setSelectedProject: (project: Project | null) => void
  setLoading: (value: boolean) => void
  setError: (error: string | null) => void
  addProject: (project: Project) => void
  updateProject: (project: Project) => void
  removeProject: (projectId: number) => void
}

export const useProjectsStore = create<ProjectsStore>((set) => ({
  projects: [],
  selectedProject: null,
  isLoading: false,
  error: null,

  setProjects: (projects) => set({ projects }),
  setSelectedProject: (selectedProject) => set({ selectedProject }),
  setLoading: (isLoading) => set({ isLoading }),
  setError: (error) => set({ error }),
  addProject: (project) =>
    set((state) => ({
      projects: [...state.projects, project],
    })),
  updateProject: (project) =>
    set((state) => ({
      projects: state.projects.map((p) => (p.id === project.id ? project : p)),
    })),
  removeProject: (projectId) =>
    set((state) => ({
      projects: state.projects.filter((p) => p.id !== projectId),
    })),
}))

interface TasksStore {
  tasks: Task[]
  selectedTask: Task | null
  isLoading: boolean
  error: string | null
  setTasks: (tasks: Task[]) => void
  setSelectedTask: (task: Task | null) => void
  setLoading: (value: boolean) => void
  setError: (error: string | null) => void
  addTask: (task: Task) => void
  updateTask: (task: Task) => void
  removeTask: (taskId: number) => void
  filterByProject: (projectId: number) => Task[]
  filterByStatus: (status: string) => Task[]
}

export const useTasksStore = create<TasksStore>((set, get) => ({
  tasks: [],
  selectedTask: null,
  isLoading: false,
  error: null,

  setTasks: (tasks) => set({ tasks }),
  setSelectedTask: (selectedTask) => set({ selectedTask }),
  setLoading: (isLoading) => set({ isLoading }),
  setError: (error) => set({ error }),
  addTask: (task) =>
    set((state) => ({
      tasks: [...state.tasks, task],
    })),
  updateTask: (task) =>
    set((state) => ({
      tasks: state.tasks.map((t) => (t.id === task.id ? task : t)),
    })),
  removeTask: (taskId) =>
    set((state) => ({
      tasks: state.tasks.filter((t) => t.id !== taskId),
    })),
  filterByProject: (projectId) => {
    return get().tasks.filter((t) => t.project_id === projectId)
  },
  filterByStatus: (status) => {
    return get().tasks.filter((t) => t.status === status)
  },
}))
