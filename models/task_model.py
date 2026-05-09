import psycopg2
from config import Config


def get_connection():
    return psycopg2.connect(Config.DATABASE_URL)


def create_task(title, description, priority, status, user_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """INSERT INTO tasks (title, description, priority, status, user_id)
           VALUES (%s, %s, %s, %s, %s) RETURNING id, title, description, priority, status, created_at""",
        (title, description, priority, status, user_id)
    )
    row = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return {
        "id": row[0], "title": row[1], "description": row[2],
        "priority": row[3], "status": row[4], "created_at": str(row[5])
    }


def get_all_tasks(user_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, title, description, priority, status, created_at FROM tasks WHERE user_id = %s ORDER BY created_at DESC",
        (user_id,)
    )
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return [
        {"id": r[0], "title": r[1], "description": r[2],
         "priority": r[3], "status": r[4], "created_at": str(r[5])}
        for r in rows
    ]


def update_task(task_id, user_id, title=None, description=None, priority=None, status=None):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id FROM tasks WHERE id = %s AND user_id = %s", (task_id, user_id)
    )
    if not cur.fetchone():
        cur.close()
        conn.close()
        return None

    fields, values = [], []
    if title:       fields.append("title = %s");       values.append(title)
    if description: fields.append("description = %s"); values.append(description)
    if priority:    fields.append("priority = %s");    values.append(priority)
    if status:      fields.append("status = %s");      values.append(status)

    if not fields:
        cur.close()
        conn.close()
        return None

    values.extend([task_id, user_id])
    query = f"UPDATE tasks SET {', '.join(fields)} WHERE id = %s AND user_id = %s RETURNING id, title, description, priority, status"
    cur.execute(query, values)
    row = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return {"id": row[0], "title": row[1], "description": row[2], "priority": row[3], "status": row[4]}


def delete_task(task_id, user_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks WHERE id = %s AND user_id = %s RETURNING id", (task_id, user_id))
    row = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return row is not None