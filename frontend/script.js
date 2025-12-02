const BASE_URL = "https://taskflow-api-xnk5.onrender.com";

async function registerUser() {
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;

  if (!username || !password) return alert("Enter both username and password");

  try {
    const res = await fetch(`${BASE_URL}/users/register`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password }),
    });

    if (!res.ok) throw new Error("Failed to register");
    const data = await res.json();
    alert(`User '${data.username}' registered successfully!`);
  } catch (err) {
    alert("Error: " + err.message);
  }
}

async function createTask() {
  const title = document.getElementById("task-title").value;
  const description = document.getElementById("task-desc").value;

  if (!title) return alert("Task title required");

  try {
    const res = await fetch(`${BASE_URL}/tasks/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title, description }),
    });
    if (!res.ok) throw new Error("Error creating task");
    alert("Task created!");
    fetchTasks();
  } catch (err) {
    alert("Error: " + err.message);
  }
}

async function fetchTasks() {
  try {
    const res = await fetch(`${BASE_URL}/tasks/`);
    const tasks = await res.json();
    const container = document.getElementById("tasks");
    container.innerHTML = "";
    tasks.forEach(t => {
      const div = document.createElement("div");
      div.className = "task" + (t.completed ? " completed" : "");
      div.innerHTML = `<b>${t.title}</b><br>${t.description || ""}`;
      container.appendChild(div);
    });
  } catch (err) {
    alert("Failed to fetch tasks");
  }
}
