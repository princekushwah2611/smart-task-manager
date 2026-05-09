const socket = io();
let allTasks = [];

// ── WebSocket events ──────────────────────────────────────
socket.on('connect',     ()   => showToast('🟢 Connected – live updates active'));
socket.on('disconnect',  ()   => showToast('🔴 Disconnected'));
socket.on('task_update', (data) => {
  if (data.type === 'created') showToast(`📌 New task added: ${data.task.title}`);
  if (data.type === 'updated') showToast(`✏️ Task updated: ${data.task.title}`);
  if (data.type === 'deleted') showToast(`🗑️ A task was deleted`);
  loadTasks();
  loadAnalytics();
});

// ── Init ──────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  loadTasks();
  loadAnalytics();
});

// ── Analytics ─────────────────────────────────────────────
async function loadAnalytics() {
  const res  = await fetch('/api/analytics');
  const data = await res.json();
  document.getElementById('total').textContent     = data.total_tasks;
  document.getElementById('completed').textContent = data.completed_tasks;
  document.getElementById('pending').textContent   = data.pending_tasks;
  document.getElementById('inprogress').textContent = data.in_progress_tasks;
  document.getElementById('pct').textContent       = data.completion_percentage + '%';
}

// ── Load tasks ────────────────────────────────────────────
async function loadTasks() {
  const res = await fetch('/api/tasks');
  allTasks  = await res.json();
  filterTasks();
}

function filterTasks() {
  const statusF   = document.getElementById('filter-status').value;
  const priorityF = document.getElementById('filter-priority').value;
  let filtered    = allTasks;

  if (statusF   !== 'all') filtered = filtered.filter(t => t.status   === statusF);
  if (priorityF !== 'all') filtered = filtered.filter(t => t.priority === priorityF);

  renderTasks(filtered);
}

function renderTasks(tasks) {
  const container = document.getElementById('task-list');
  if (!tasks.length) {
    container.innerHTML = '<div class="no-tasks">No tasks found. Add one above! 🎯</div>';
    return;
  }
  container.innerHTML = tasks.map(t => `
    <div class="task-item ${t.status === 'completed' ? 'completed-task' : ''}" id="task-${t.id}">
      <div class="task-info">
        <h3>${escapeHtml(t.title)}</h3>
        ${t.description ? `<p>${escapeHtml(t.description)}</p>` : ''}
        <div class="task-meta">
          <span class="badge badge-${t.priority}">${capitalize(t.priority)} Priority</span>
          <span class="badge badge-${t.status}">${capitalize(t.status.replace('_',' '))}</span>
          <span style="font-size:.75rem;color:#94a3b8">${new Date(t.created_at).toLocaleDateString()}</span>
        </div>
      </div>
      <div class="task-actions">
        <button class="btn btn-sm btn-primary" onclick="openEdit(${t.id})">✏️ Edit</button>
        <button class="btn btn-sm btn-danger"  onclick="deleteTask(${t.id})">🗑️ Delete</button>
      </div>
    </div>
  `).join('');
}

// ── Add task ──────────────────────────────────────────────
async function addTask() {
  const title       = document.getElementById('task-title').value.trim();
  const description = document.getElementById('task-desc').value.trim();
  const priority    = document.getElementById('task-priority').value;
  const status      = document.getElementById('task-status').value;

  if (!title) { showToast('⚠️ Title is required'); return; }

  const res  = await fetch('/api/tasks', {
    method:  'POST',
    headers: { 'Content-Type': 'application/json' },
    body:    JSON.stringify({ title, description, priority, status })
  });
  const task = await res.json();

  if (res.ok) {
    document.getElementById('task-title').value = '';
    document.getElementById('task-desc').value  = '';
    socket.emit('task_created', task);
    await loadTasks();
    await loadAnalytics();
    showToast('✅ Task added!');
  } else {
    showToast('❌ ' + task.error);
  }
}

// ── Delete task ───────────────────────────────────────────
async function deleteTask(id) {
  if (!confirm('Delete this task?')) return;
  const res = await fetch(`/api/tasks/${id}`, { method: 'DELETE' });
  if (res.ok) {
    socket.emit('task_deleted', { task_id: id });
    await loadTasks();
    await loadAnalytics();
    showToast('🗑️ Task deleted');
  }
}

// ── Edit modal ────────────────────────────────────────────
function openEdit(id) {
  const task = allTasks.find(t => t.id === id);
  if (!task) return;
  document.getElementById('edit-id').value       = task.id;
  document.getElementById('edit-title').value    = task.title;
  document.getElementById('edit-desc').value     = task.description || '';
  document.getElementById('edit-priority').value = task.priority;
  document.getElementById('edit-status').value   = task.status;
  document.getElementById('modal').classList.remove('hidden');
}

function closeModal() {
  document.getElementById('modal').classList.add('hidden');
}

async function saveEdit() {
  const id       = document.getElementById('edit-id').value;
  const title    = document.getElementById('edit-title').value.trim();
  const description = document.getElementById('edit-desc').value.trim();
  const priority = document.getElementById('edit-priority').value;
  const status   = document.getElementById('edit-status').value;

  const res  = await fetch(`/api/tasks/${id}`, {
    method:  'PUT',
    headers: { 'Content-Type': 'application/json' },
    body:    JSON.stringify({ title, description, priority, status })
  });
  const task = await res.json();

  if (res.ok) {
    closeModal();
    socket.emit('task_updated', task);
    await loadTasks();
    await loadAnalytics();
    showToast('✅ Task updated!');
  } else {
    showToast('❌ ' + task.error);
  }
}

// ── Logout ────────────────────────────────────────────────
async function logout() {
  await fetch('/logout', { method: 'POST' });
  window.location.href = '/login';
}

// ── Helpers ───────────────────────────────────────────────
function showToast(msg) {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.classList.remove('hidden');
  setTimeout(() => t.classList.add('hidden'), 3000);
}

function escapeHtml(str) {
  return str.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
}

function capitalize(str) {
  return str.charAt(0).toUpperCase() + str.slice(1);
}