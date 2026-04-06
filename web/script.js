const API = "http://127.0.0.1:5000";

async function fetchTasks() {
  const res = await fetch(`${API}/tasks`);
  const data = await res.json();

  const container = document.getElementById("tasks");
  container.innerHTML = "";

  data.forEach(task => {
    container.innerHTML += `
      <div class="task">
        <h3>${task.title}</h3>
        <p>${task.description}</p>
        <small>Deadline: ${task.due_date}</small><br>
        <button onclick="deleteTask(${task.id})">Delete</button>
      </div>
    `;
  });
}

async function addTask() {
  const title = document.getElementById("title").value;
  const description = document.getElementById("description").value;
  const due_date = document.getElementById("due_date").value;

  const res = await fetch(`${API}/tasks`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({title, description, due_date})
  });

  const data = await res.json();

  if (data.error) {
    alert(data.error);
  }

  fetchTasks();
}

async function deleteTask(id) {
  await fetch(`${API}/tasks/${id}`, { method: "DELETE" });
  fetchTasks();
}

// Dark mode toggle
document.getElementById("themeToggle").onclick = () => {
  document.body.classList.toggle("dark");
};

// Init
fetchTasks();