from flask import Flask, render_template, request, redirect
from datetime import datetime

app = Flask(__name__)

tasks = []

@app.route('/')
def home():
    search = request.args.get('search', '').lower()

    filtered_tasks = [
        task for task in tasks
        if search in task["name"].lower()
    ]

    total_tasks = len(tasks)
    completed_tasks = sum(
        1 for task in tasks
        if task["status"] == "Completed"
    )
    pending_tasks = total_tasks - completed_tasks

    return render_template(
        'index.html',
        tasks=filtered_tasks,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        search=search
    )

@app.route('/add', methods=['POST'])
def add_task():
    task_name = request.form.get('task')
    priority = request.form.get('priority')

    if task_name:
        tasks.append({
            "name": task_name,
            "priority": priority,
            "status": "Pending",
            "date": datetime.now().strftime("%d-%m-%Y")
        })

    return redirect('/')

@app.route('/complete/<int:index>')
def complete_task(index):
    if 0 <= index < len(tasks):
        tasks[index]["status"] = "Completed"

    return redirect('/')

@app.route('/delete/<int:index>')
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)