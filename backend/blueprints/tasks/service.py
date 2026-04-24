from .models import Task
from extensions import db

def get_all_tasks():
    return Task.query.all()

def get_task(task_id):
    return Task.query.get_or_404(task_id)

def create_task(data):
    task = Task(**data)
    db.session.add(task)
    db.session.commit()
    return task

def update_task(task_id, data):
    task = get_task(task_id)
    for key, value in data.items():
        setattr(task, key, value)
    db.session.commit()
    return task

def delete_task(task_id):
    task = get_task(task_id)
    db.session.delete(task)
    db.session.commit()
