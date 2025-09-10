import React, { useState } from 'react'
import { register } from '../services/api'
import "../styles/auth-register.css";
export default function Register({ setView }) {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [fullName, setFullName] = useState('')

  async function handleRegister(e) {
    e.preventDefault()
    try {
      await register(email, password, fullName)
      alert('Registrado con éxito')
      setView('login')
    } catch {
      alert('Error al registrarse')
    }
  }


  return (
    <div className="auth-container">
      <h2>Registro</h2>
      <form onSubmit={handleRegister}>
        <input
          placeholder="Email"
          value={email}
          onChange={e => setEmail(e.target.value)}
        />
        <input
          placeholder="Nombre completo (opcional)"
          value={fullName}
          onChange={e => setFullName(e.target.value)}
        />
        <input
          type="password"
          placeholder="Contraseña"
          value={password}
          onChange={e => setPassword(e.target.value)}
        />
        <button type="submit">Registrar</button>
      </form>
      <button onClick={() => setView('login')}>Volver a login</button>
    </div>
  )
}
