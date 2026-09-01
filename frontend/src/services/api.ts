import axios, { AxiosInstance, AxiosError } from 'axios'

// Send browser requests through Vite's same-origin development proxy. Vite then
// forwards them to the FastAPI process on 127.0.0.1:8000.
const API_URL = '/api'

export interface User {
  id: number
  name: string
  email: string
  created_at: string
  updated_at: string
}

export interface Project {
  id: number
  name: string
  description: string | null
  owner_id: number
  created_at: string
  updated_at: string
}

export interface ProjectDetail extends Project {
  owner: User
  tasks: Task[]
}

export interface Task {
  id: number
  title: string
  description: string | null
  status: 'todo' | 'in_progress' | 'completed'
  project_id: number
  created_at: string
  updated_at: string
}

export interface TaskDetail extends Task {
  project: Project
}

export interface AuthResponse {
  access_token: string
  token_type: string
  user: User
}

export interface ErrorResponse {
  detail: string | Array<{ msg?: string }>
  status_code?: number
}

export type TaskStatus = Task['status']

export function getApiErrorMessage(error: unknown, fallback: string): string {
  if (axios.isAxiosError<ErrorResponse>(error)) {
    const detail = error.response?.data?.detail
    if (typeof detail === 'string') return detail
    if (Array.isArray(detail)) return detail.map((item) => item.msg).filter(Boolean).join(', ') || fallback
    if (!error.response) return 'Unable to reach the API. Ensure the FastAPI server is running.'
  }
  return fallback
}

class ApiClient {
  private client: AxiosInstance

  constructor() {
    this.client = axios.create({
      baseURL: API_URL,
      headers: {
        'Content-Type': 'application/json',
      },
    })

    // Add token to requests if available
    this.client.interceptors.request.use(
      (config) => {
        const token = localStorage.getItem('access_token')
        if (token) {
          config.headers.Authorization = `Bearer ${token}`
        }
        return config
      },
      (error) => Promise.reject(error)
    )

    // Handle errors
    this.client.interceptors.response.use(
      (response) => response,
      (error: AxiosError<ErrorResponse>) => {
        if (error.response?.status === 401) {
          localStorage.removeItem('access_token')
          localStorage.removeItem('user')
          // The route guard reacts to this event without a hard page reload.
          window.dispatchEvent(new Event('taskflow:unauthorized'))
        }
        return Promise.reject(error)
      }
    )
  }

  // ==================== Auth ====================

  async register(name: string, email: string, password: string): Promise<User> {
    const response = await this.client.post<User>('/auth/register', {
      name,
      email,
      password,
    })
    return response.data
  }

  async login(email: string, password: string): Promise<AuthResponse> {
    const response = await this.client.post<AuthResponse>('/auth/login', {
      email,
      password,
    })
    const { access_token, user } = response.data
    localStorage.setItem('access_token', access_token)
    localStorage.setItem('user', JSON.stringify(user))
    return response.data
  }

  async logout(): Promise<void> {
    localStorage.removeItem('access_token')
    localStorage.removeItem('user')
  }

  async getCurrentUser(): Promise<User> {
    const response = await this.client.get<User>('/users/me')
    return response.data
  }

  // ==================== Users ====================

  async getUser(userId: number): Promise<User> {
    const response = await this.client.get<User>(`/users/${userId}`)
    return response.data
  }

  async getUsers(skip = 0, limit = 100): Promise<User[]> {
    const response = await this.client.get<User[]>('/users/', {
      params: { skip, limit },
    })
    return response.data
  }

  async updateUser(userId: number, data: Partial<User>): Promise<User> {
    const response = await this.client.put<User>(`/users/${userId}`, data)
    return response.data
  }

  async deleteUser(userId: number): Promise<void> {
    await this.client.delete(`/users/${userId}`)
  }

  // ==================== Projects ====================

  async createProject(name: string, description?: string): Promise<Project> {
    const response = await this.client.post<Project>('/projects/', {
      name,
      description,
    })
    return response.data
  }

  async getProject(projectId: number): Promise<ProjectDetail> {
    const response = await this.client.get<ProjectDetail>(`/projects/${projectId}`)
    return response.data
  }

  async getProjects(skip = 0, limit = 100): Promise<Project[]> {
    const response = await this.client.get<Project[]>('/projects/', {
      params: { skip, limit },
    })
    return response.data
  }

  async updateProject(
    projectId: number,
    data: Partial<Pick<Project, 'name' | 'description'>>
  ): Promise<Project> {
    const response = await this.client.put<Project>(`/projects/${projectId}`, data)
    return response.data
  }

  async deleteProject(projectId: number): Promise<void> {
    await this.client.delete(`/projects/${projectId}`)
  }

  // ==================== Tasks ====================

  async createTask(
    title: string,
    projectId: number,
    description?: string,
    status: TaskStatus = 'todo'
  ): Promise<Task> {
    const response = await this.client.post<Task>('/tasks/', {
      title,
      description,
      status,
      project_id: projectId,
    })
    return response.data
  }

  async getTask(taskId: number): Promise<TaskDetail> {
    const response = await this.client.get<TaskDetail>(`/tasks/${taskId}`)
    return response.data
  }

  async getTasks(
    projectId?: number,
    status?: TaskStatus,
    skip = 0,
    limit = 100
  ): Promise<Task[]> {
    const response = await this.client.get<Task[]>('/tasks/', {
      params: {
        project_id: projectId,
        status,
        skip,
        limit,
      },
    })
    return response.data
  }

  async updateTask(taskId: number, data: Partial<Pick<Task, 'title' | 'description' | 'status'>>): Promise<Task> {
    const response = await this.client.put<Task>(`/tasks/${taskId}`, data)
    return response.data
  }

  async deleteTask(taskId: number): Promise<void> {
    await this.client.delete(`/tasks/${taskId}`)
  }

  // ==================== Utilities ====================

  async healthCheck(): Promise<{ status: string; database: string }> {
    const response = await this.client.get('/health')
    return response.data
  }
}

export const apiClient = new ApiClient()
