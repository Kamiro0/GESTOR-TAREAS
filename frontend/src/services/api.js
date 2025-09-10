import axios from 'axios'

const API_URL = 'http://127.0.0.1:8000'

export async function login(email, password) {
  const data = new URLSearchParams()
  data.append('username', email)
  data.append('password', password)
  const res = await axios.post(`${API_URL}/token`, data, {
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
  })
  return res.data
}

export async function register(email, password, full_name) {
  const res = await axios.post(`${API_URL}/register`, { email, password, full_name })
  return res.data
}

export async function getTasks(token) {
  const res = await axios.get(`${API_URL}/tasks`, {
    headers: { Authorization: `Bearer ${token}` }
  })
  return res.data
}

export async function createTask(token, task) {
  const res = await axios.post(`${API_URL}/tasks`, task, {
    headers: { Authorization: `Bearer ${token}` }
  })
  return res.data
}

export async function updateTask(token, id, task) {
  const res = await axios.put(`${API_URL}/tasks/${id}`, task, {
    headers: { Authorization: `Bearer ${token}` }
  })
  return res.data
}

export async function deleteTask(token, id) {
  const res = await axios.delete(`${API_URL}/tasks/${id}`, {
    headers: { Authorization: `Bearer ${token}` }
  })
  return res.data
}
