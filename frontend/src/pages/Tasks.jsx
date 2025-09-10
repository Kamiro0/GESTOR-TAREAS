import React, { useState } from 'react'
import "../styles/tasks.css";

export default function Tasks() {
  const [tasks, setTasks] = useState([
    { id: 1, title: "Hacer ejercicio", completed: false, priority: "high" },
    { id: 2, title: "Estudiar React", completed: false, priority: "medium" },
  ])
  const [newTask, setNewTask] = useState("")

  const addTask = () => {
    if(newTask.trim() === "") return;
    const id = tasks.length + 1;
    setTasks([...tasks, { id, title: newTask, completed: false, priority: "low" }])
    setNewTask("")
  }

  const toggleComplete = (id) => {
    setTasks(tasks.map(t => t.id === id ? { ...t, completed: !t.completed } : t))
  }

  const deleteTask = (id) => {
    setTasks(tasks.filter(t => t.id !== id))
  }

  return (
    <div className="task-container">
      <div className="task-header">
        <h2>Mis Tareas</h2>
      </div>

      <form className="add-task-form" onSubmit={e => { e.preventDefault(); addTask(); }}>
        <input 
          type="text" 
          placeholder="Nueva tarea..." 
          value={newTask} 
          onChange={e => setNewTask(e.target.value)} 
        />
        <button type="submit">Agregar</button>
      </form>

      <ul className="task-list">
        {tasks.map(task => (
          <li key={task.id} className={`task-item ${task.completed ? 'completed' : ''}`}>
            <div className="task-left">
              <input type="checkbox" checked={task.completed} onChange={() => toggleComplete(task.id)} />
              <span>{task.title}</span>
            </div>
            <div className="task-right">
              <span className={`task-priority priority-${task.priority}`}>{task.priority}</span>
              <button onClick={() => deleteTask(task.id)}>🗑️</button>
            </div>
          </li>
        ))}
      </ul>
    </div>
  )
}
