import { useEffect, useState } from 'react'
import { Navigate, Route, Routes, useNavigate } from 'react-router-dom'
import { BrowserRouter } from 'react-router-dom'
import LoginPage from './pages/LoginPage'
import RegisterPage from './pages/RegisterPage'
import DashboardPage from './pages/DashboardPage'
import { apiClient } from './services/api'
import { useAuthStore } from './store'

function PrivateRoute({ children }: { children: React.ReactNode }) {
  const isAuthenticated = useAuthStore((state) => state.isAuthenticated)
  return isAuthenticated ? <>{children}</> : <Navigate to="/login" replace />
}

function PublicRoute({ children }: { children: React.ReactNode }) {
  const isAuthenticated = useAuthStore((state) => state.isAuthenticated)
  return isAuthenticated ? <Navigate to="/" replace /> : <>{children}</>
}

export default function App() {
  const navigate = useNavigate()
  const setUser = useAuthStore((state) => state.setUser)
  const setAuthenticated = useAuthStore((state) => state.setAuthenticated)
  const setLoading = useAuthStore((state) => state.setLoading)
  const logout = useAuthStore((state) => state.logout)
  const [isBootstrapping, setIsBootstrapping] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem('access_token')
    const user = localStorage.getItem('user')

    if (token && user) {
      try {
        setUser(JSON.parse(user))
        setAuthenticated(true)
        apiClient.getCurrentUser().then(setUser).catch(() => {
          logout()
          localStorage.removeItem('access_token')
          localStorage.removeItem('user')
          navigate('/login')
        })
      } catch {
        logout()
        localStorage.removeItem('access_token')
        localStorage.removeItem('user')
      }
    }

    setLoading(false)
    setIsBootstrapping(false)
  }, [logout, navigate, setAuthenticated, setLoading, setUser])

  useEffect(() => {
    const handleUnauthorized = () => {
      logout()
      navigate('/login', { replace: true })
    }
    window.addEventListener('taskflow:unauthorized', handleUnauthorized)
    return () => window.removeEventListener('taskflow:unauthorized', handleUnauthorized)
  }, [logout, navigate])

  if (isBootstrapping) {
    return <div className="app-shell">Loading...</div>
  }

  return (
    <Routes>
      <Route path="/login" element={<PublicRoute><LoginPage /></PublicRoute>} />
      <Route path="/register" element={<PublicRoute><RegisterPage /></PublicRoute>} />
      <Route
        path="/"
        element={
          <PrivateRoute>
            <DashboardPage />
          </PrivateRoute>
        }
      />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  )
}

export function AppWrapper() {
  return (
    <BrowserRouter>
      <App />
    </BrowserRouter>
  )
}
