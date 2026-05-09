from flask import Blueprint, request, jsonify, session, render_template
from models.task_model import create_task, get_all_tasks, update_task, delete_task
from analytics.analytics import get_analytics
from functools import wraps

task_bp = Blueprint('tasks', __name__)


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({"error": "Unauthorized. Please login."}), 401
        return f(*args, **kwargs)
    return decorated


@task_bp.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', username=session.get('username'))


# ── REST API ──────────────────────────────────────────────

@task_bp.route('/api/tasks', methods=['GET'])
@login_required
def api_get_tasks():
    tasks = get_all_tasks(session['user_id'])
    return jsonify(tasks), 200


@task_bp.route('/api/tasks', methods=['POST'])
@login_required
def api_create_task():
    data        = request.get_json()
    title       = data.get('title', '').strip()
    description = data.get('description', '').strip()
    priority    = data.get('priority', 'medium')
    status      = data.get('status', 'pending')

    if not title:
        return jsonify({"error": "Title is required"}), 400
    if priority not in ('low', 'medium', 'high'):
        return jsonify({"error": "Priority must be low, medium, or high"}), 400
    if status not in ('pending', 'in_progress', 'completed'):
        return jsonify({"error": "Invalid status"}), 400

    task = create_task(title, description, priority, status, session['user_id'])
    return jsonify(task), 201


@task_bp.route('/api/tasks/<int:task_id>', methods=['PUT'])
@login_required
def api_update_task(task_id):
    data  = request.get_json()
    task  = update_task(
        task_id, session['user_id'],
        data.get('title'), data.get('description'),
        data.get('priority'), data.get('status')
    )
    if not task:
        return jsonify({"error": "Task not found or no changes made"}), 404
    return jsonify(task), 200


@task_bp.route('/api/tasks/<int:task_id>', methods=['DELETE'])
@login_required
def api_delete_task(task_id):
    success = delete_task(task_id, session['user_id'])
    if not success:
        return jsonify({"error": "Task not found"}), 404
    return jsonify({"message": "Task deleted successfully"}), 200


@task_bp.route('/api/analytics', methods=['GET'])
@login_required
def api_analytics():
    data = get_analytics(session['user_id'])
    return jsonify(data), 200