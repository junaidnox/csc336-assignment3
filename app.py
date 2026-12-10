import os
import mysql.connector
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!doctype html>
<title>CSC336 Task Manager</title>
<h1>Student Task Manager - Muhammed Junaid (FA23-BCT-057)</h1>
<form method="post" action="/add">
  <input type="text" name="task" id="taskInput" placeholder="Enter task" required>
  <button type="submit" id="addBtn">Add Task</button>
</form>
<ul id="taskList">
  {% for t in tasks %}<li>{{ t }}</li>{% endfor %}
</ul>
"""


def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "mysql-db"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "rootpass"),
        database=os.getenv("DB_NAME", "tasksdb"),
    )


def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "CREATE TABLE IF NOT EXISTS tasks "
        "(id INT AUTO_INCREMENT PRIMARY KEY, title VARCHAR(255))"
    )
    conn.commit()
    cur.close()
    conn.close()


@app.route("/", methods=["GET"])
def index():
    init_db()
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT title FROM tasks")
    rows = [r[0] for r in cur.fetchall()]
    cur.close()
    conn.close()
    return render_template_string(HTML, tasks=rows)


@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task", "").strip()
    if task:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("INSERT INTO tasks (title) VALUES (%s)", (task,))
        conn.commit()
        cur.close()
        conn.close()
    return index()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
# trigger webhook
