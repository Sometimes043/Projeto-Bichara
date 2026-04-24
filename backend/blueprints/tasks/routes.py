from flask import Blueprint, request, jsonify
from .service import *

tasks_bp = Blueprint("tasks", __name__)

@tasks_bp.route("/", methods=["GET"])
def list_tasks():
    tasks = get_all_tasks()
    return jsonify([{
        "id": t.id,
        "title": t.title,
        "description": t.description,
        "done": t.done
    } for t in tasks])

@tasks_bp.route("/<int:id>", methods=["GET"])
def get_one(id):
    t = get_task(id)
    return jsonify({"id": t.id, "title": t.title})

@tasks_bp.route("/", methods=["POST"])
def create():
    data = request.json
    task = create_task(data)
    return jsonify({"id": task.id}), 201

@tasks_bp.route("/<int:id>", methods=["PUT"])
def update(id):
    task = update_task(id, request.json)
    return jsonify({"id": task.id})

@tasks_bp.route("/<int:id>", methods=["DELETE"])
def delete(id):
    delete_task(id)
    return "", 204
