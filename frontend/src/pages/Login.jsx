import React, { useState } from 'react'
import { login } from '../services/api'
import "../styles/auth-login.css";

export default function Login({ setToken, setView }) {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')

  async function handleSubmit(e) {
    e.preventDefault()
    try {
      const data = await login(email, password)
      setToken(data.access_token)
    } catch (err) {
      alert('Error al iniciar sesión')
    }
  }

  return (
    <div className="login-container">
      <h2>Iniciar sesión</h2>
      <form onSubmit={handleSubmit}>
        <input 
          type="email"
          placeholder="Correo electrónico" 
          value={email} 
          onChange={e => setEmail(e.target.value)} 
          required
        />
        <input 
          type="password" 
          placeholder="Contraseña" 
          value={password} 
          onChange={e => setPassword(e.target.value)} 
          required
        />
        <button type="submit">Entrar</button>
      </form>
      <button onClick={() => setView('register')}>Ir a registro</button>
    </div>
  )
}
