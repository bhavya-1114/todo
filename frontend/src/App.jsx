import { useCallback, useEffect, useState } from "react";

const API_URL = import.meta.env.VITE_API_URL || "";

async function request(path, options) {
  const response = await fetch(`${API_URL}/api${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });

  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new Error(body.error || "Something went wrong. Please try again.");
  }

  return response.status === 204 ? null : response.json();
}

function App() {
  const [tasks, setTasks] = useState([]);
  const [title, setTitle] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const loadTasks = useCallback(async () => {
    setError("");
    try {
      setTasks(await request("/tasks"));
    } catch (loadError) {
      setError(loadError.message);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadTasks();
  }, [loadTasks]);

  async function addTask(event) {
    event.preventDefault();
    setError("");
    try {
      await request("/tasks", {
        method: "POST",
        body: JSON.stringify({ title }),
      });
      setTitle("");
      await loadTasks();
    } catch (addError) {
      setError(addError.message);
    }
  }

  async function toggleTask(task) {
    setError("");
    try {
      await request(`/tasks/${task.id}`, {
        method: "PATCH",
        body: JSON.stringify({ completed: !task.completed }),
      });
      await loadTasks();
    } catch (updateError) {
      setError(updateError.message);
    }
  }

  async function deleteTask(task) {
    setError("");
    try {
      await request(`/tasks/${task.id}`, { method: "DELETE" });
      await loadTasks();
    } catch (deleteError) {
      setError(deleteError.message);
    }
  }

  return (
    <main className="page">
      <header className="topbar">
        <a className="brand" href="/" aria-label="My Tasks home">
          <span className="brand-icon" aria-hidden="true">✓</span>
          <span>daymark</span>
        </a>
        <span className="topbar-note">A little progress, every day.</span>
      </header>

      <section className="todo-card" aria-labelledby="page-title">
        <div className="intro">
          <p className="eyebrow">YOUR PERSONAL SPACE</p>
          <h1 id="page-title">Make today<br />count<span>.</span></h1>
          <p className="subtitle">One thing at a time. You've got this.</p>
        </div>

        <form className="add-form" onSubmit={addTask}>
          <label className="sr-only" htmlFor="task-title">Add a task</label>
          <input
            id="task-title"
            name="title"
            type="text"
            maxLength={200}
            placeholder="What needs to get done?"
            autoComplete="off"
            required
            value={title}
            onChange={(event) => setTitle(event.target.value)}
          />
          <button type="submit" className="add-button">
            <span aria-hidden="true">＋</span> Add task
          </button>
        </form>

        {error && <p className="message error" role="alert">{error}</p>}

        <div className="list-heading">
          <h2>Your tasks</h2>
          <span className="task-count">{tasks.length} total</span>
        </div>

        {loading ? (
          <p className="list-status" role="status">Loading your tasks…</p>
        ) : tasks.length ? (
          <ul className="task-list">
            {tasks.map((task) => (
              <li
                className={`task-item${task.completed ? " is-complete" : ""}`}
                key={task.id}
              >
                <input
                  className="task-checkbox"
                  type="checkbox"
                  id={`task-${task.id}`}
                  checked={task.completed}
                  aria-label={`Mark ${task.title} ${task.completed ? "incomplete" : "complete"}`}
                  onChange={() => toggleTask(task)}
                />
                <label className="task-title" htmlFor={`task-${task.id}`}>
                  {task.title}
                </label>
                <button
                  className="delete-button"
                  type="button"
                  aria-label={`Delete ${task.title}`}
                  title="Delete task"
                  onClick={() => deleteTask(task)}
                >
                  ×
                </button>
              </li>
            ))}
          </ul>
        ) : (
          <div className="empty-state">
            <span className="empty-icon" aria-hidden="true">✳</span>
            <p className="empty-title">Your list is a blank canvas.</p>
            <p>Add a task above and get the ball rolling.</p>
          </div>
        )}

        <footer className="card-footer">Small steps add up.</footer>
      </section>

      <p className="page-note">Keep it simple. Keep moving.</p>
    </main>
  );
}

export default App;
