import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { Button } from '../components/Button'
import { Input } from '../components/Input'
import { apiClient, getApiErrorMessage } from '../services/api'
import { useAuthStore } from '../store'

export default function LoginPage() {
  const navigate = useNavigate()
  const setUser = useAuthStore((state) => state.setUser)
  const setAuthenticated = useAuthStore((state) => state.setAuthenticated)
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [isSubmitting, setIsSubmitting] = useState(false)

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault()
    setError('')
    setIsSubmitting(true)

    try {
      const response = await apiClient.login(email, password)
      setUser(response.user)
      setAuthenticated(true)
      navigate('/')
    } catch (err: unknown) {
      setError(getApiErrorMessage(err, 'Invalid email or password.'))
    } finally {
      setIsSubmitting(false)
    }
  }

  return (
    <div className="auth-shell">
      <form className="auth-card" onSubmit={handleSubmit}>
        <h1>TaskFlow Pro</h1>
        <h2>Welcome back</h2>
        <Input label="Email" type="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
        <Input label="Password" type="password" value={password} onChange={(e) => setPassword(e.target.value)} required />
        {error && <p className="error-message">{error}</p>}
        <Button type="submit" isLoading={isSubmitting} className="full-width">Login</Button>
        <p className="auth-footer">
          Need an account? <Link to="/register">Create one</Link>
        </p>
      </form>
    </div>
  )
}
