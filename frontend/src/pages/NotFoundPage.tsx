import { Link } from 'react-router-dom'

export default function NotFoundPage() {
  return (
    <div className="auth-shell">
      <div className="auth-card">
        <h1>Page not found</h1>
        <p>The page you requested does not exist.</p>
        <Link to="/">Return home</Link>
      </div>
    </div>
  )
}
