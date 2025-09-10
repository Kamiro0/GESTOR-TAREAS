import React, { useState } from 'react'
import Login from './pages/Login'
import Register from './pages/Register'
import Tasks from './pages/Tasks'

function App() {
  const [token, setToken] = useState(null)
  const [view, setView] = useState('login')

  if (!token) {
    return (
      <div>
        {view === 'login' && <Login setToken={setToken} setView={setView} />}
        {view === 'register' && <Register setView={setView} />}
      </div>
    )
  }
  return <Tasks token={token} />
}

export default App
