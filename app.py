from flask import Flask, redirect, url_for
from flask_socketio import SocketIO, emit
from config import Config
from routes.auth_routes import auth_bp
from routes.task_routes import task_bp

app = Flask(__name__)
app.config.from_object(Config)

socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(task_bp)


@app.route('/')
def index():
    return redirect(url_for('auth.login'))


# ── WebSocket events ──────────────────────────────────────

@socketio.on('connect')
def on_connect():
    emit('notification', {'message': 'Connected to Smart Task Manager!'})


@socketio.on('task_created')
def on_task_created(data):
    emit('task_update', {'type': 'created', 'task': data}, broadcast=True)


@socketio.on('task_updated')
def on_task_updated(data):
    emit('task_update', {'type': 'updated', 'task': data}, broadcast=True)


@socketio.on('task_deleted')
def on_task_deleted(data):
    emit('task_update', {'type': 'deleted', 'task_id': data.get('task_id')}, broadcast=True)


if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5001)