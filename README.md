# 🗂️ Smart Task Manager

A Flask-based task management system with PostgreSQL, WebSockets, Pandas analytics, and a clean UI.

## Tech Stack
- **Backend:** Python, Flask, Flask-SocketIO
- **Database:** PostgreSQL
- **Analytics:** Pandas, NumPy
- **Frontend:** HTML, CSS, Vanilla JS

## Setup

### 1. Clone & install dependencies
```bash
git clone <your-repo-url>
cd smart-task-manager
pip install -r requirements.txt
```

### 2. Setup PostgreSQL
```bash
createdb smart_task_db
psql smart_task_db < database/schema.sql
```

### 3. Configure environment (optional)
```bash
export DB_NAME=smart_task_db
export DB_USER=postgres
export DB_PASSWORD=postgres
export SECRET_KEY=your-secret-key
```

### 4. Run the app
```bash
python app.py
```

Visit `http://localhost:5000`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /register | Register user |
| POST | /login | Login user |
| POST | /logout | Logout user |
| GET | /api/tasks | Get all tasks |
| POST | /api/tasks | Create task |
| PUT | /api/tasks/:id | Update task |
| DELETE | /api/tasks/:id | Delete task |
| GET | /api/analytics | Get analytics |# smart-task-manager
