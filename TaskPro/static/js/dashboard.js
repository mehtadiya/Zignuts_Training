if (!localStorage.getItem('access')) goToLogin();

const form = document.getElementById('task-form');
const list = document.getElementById('task-list');
const formTitle = document.getElementById('form-title');
const saveButton = document.getElementById('save-button');
const cancelButton = document.getElementById('cancel-button');

let tasks = [];
let editingId = null;
const searchInput = document.getElementById('search');
const priorityFilter = document.getElementById('priority-filter');
const statusTabs = document.getElementById('status-tabs');
let statusFilter = '';
let searchTimer;

function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

async function loadTasks() {
  const params = new URLSearchParams({
    search: searchInput.value.trim(),
    status: statusFilter,
    priority: priorityFilter.value,
  });
  const response = await authFetch(`/api/tasks/?${params}`);
  if (!response.ok) return showMessage('Could not load tasks.', 'danger');
  tasks = await response.json();
  renderTasks();
}

function renderTasks() {
  if (tasks.length === 0) {
    list.innerHTML = '<p class="text-muted">No tasks found.</p>';
    return;
  }
  list.innerHTML = tasks.map((task) => `
    <div class="card task-card p-3 mb-3">
      <h5 class="${task.status === 'Completed' ? 'text-decoration-line-through' : ''}">
        ${escapeHtml(task.title)}
      </h5>
      <p class="mb-1">${escapeHtml(task.description)}</p>
      <small class="text-muted">Due: ${task.due_date} | ${task.priority} | ${task.status}</small>
      <div class="mt-2" data-id="${task.id}">
        ${task.status === 'Pending'
          ? '<button class="btn btn-sm btn-success" data-action="complete">Complete</button>'
          : ''}
        <button class="btn btn-sm btn-outline-primary" data-action="edit">Edit</button>
        <button class="btn btn-sm btn-outline-danger" data-action="delete">Delete</button>
      </div>
    </div>
  `).join('');
}

function resetForm() {
  editingId = null;
  form.reset();
  formTitle.textContent = 'Add Task';
  saveButton.textContent = 'Add Task';
  cancelButton.classList.add('d-none');
}

function startEdit(task) {
  editingId = task.id;
  for (const field of ['title', 'description', 'due_date', 'priority']) {
    form.elements[field].value = task[field];
  }
  formTitle.textContent = 'Edit Task';
  saveButton.textContent = 'Save Changes';
  cancelButton.classList.remove('d-none');
  window.scrollTo(0, 0);
}

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const url = editingId ? `/api/tasks/${editingId}/` : '/api/tasks/';
  const response = await authFetch(url, {
    method: editingId ? 'PUT' : 'POST',
    body: JSON.stringify(Object.fromEntries(new FormData(form))),
  });

  if (!response.ok) {
    return showMessage(getErrorText(await response.json()), 'danger');
  }
  showMessage(editingId ? 'Task updated.' : 'Task added.', 'success');
  resetForm();
  loadTasks();
});

list.addEventListener('click', async (event) => {
  const action = event.target.dataset.action;
  if (!action) return;

  const id = Number(event.target.parentElement.dataset.id);
  if (action === 'edit') return startEdit(tasks.find((t) => t.id === id));
  if (action === 'delete' && !confirm('Delete this task?')) return;

  const options = action === 'delete'
    ? { method: 'DELETE' }
    : { method: 'PATCH', body: JSON.stringify({ status: 'Completed' }) };
  const response = await authFetch(`/api/tasks/${id}/`, options);

  if (!response.ok) return showMessage('Action failed.', 'danger');
  showMessage(action === 'delete' ? 'Task deleted.' : 'Task completed.', 'success');
  if (id === editingId) resetForm();
  loadTasks();
});

cancelButton.addEventListener('click', resetForm);
loadTasks();

searchInput.addEventListener('input', () => {
  clearTimeout(searchTimer);
  searchTimer = setTimeout(loadTasks, 300);
});

priorityFilter.addEventListener('change', loadTasks);

statusTabs.addEventListener('click', (event) => {
  if (!event.target.matches('button')) return;
  statusTabs.querySelector('.active').classList.remove('active');
  event.target.classList.add('active');
  statusFilter = event.target.dataset.status;
  loadTasks();
});

document.getElementById('logout-button').addEventListener('click', goToLogin);

async function loadUser() {
  const response = await authFetch('/api/auth/me/');
  if (response.ok) {
    const user = await response.json();
    document.getElementById('welcome').textContent = `${user.username}'s Tasks`;
  }
}

loadUser();