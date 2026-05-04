from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views.decorators.http import require_http_methods
from bson import ObjectId
from bson.errors import InvalidId
from .db import get_tasks_collection
import datetime


def serialize_task(task):
    task["id"] = str(task["_id"])
    del task["_id"]
    return task


def index(request):
    col = get_tasks_collection()
    tasks = [serialize_task(t) for t in col.find().sort("created_at", -1)]
    return render(request, "tasks/index.html", {"tasks": tasks})


@require_http_methods(["POST"])
def create_task(request):
    title = request.POST.get("title", "").strip()
    description = request.POST.get("description", "").strip()
    completed = request.POST.get("completed") == "on"

    errors = []
    if len(title) < 3:
        errors.append("Title must be at least 3 characters.")
    if len(title) > 120:
        errors.append("Title must be at most 120 characters.")
    if len(description) > 1000:
        errors.append("Description must be at most 1000 characters.")

    if errors:
        return render(request, "tasks/partials/form.html", {
            "errors": errors,
            "form": {"title": title, "description": description, "completed": completed}
        })

    col = get_tasks_collection()
    col.insert_one({
        "title": title,
        "description": description,
        "completed": completed,
        "created_at": datetime.datetime.utcnow(),
    })

    tasks = [serialize_task(t) for t in col.find().sort("created_at", -1)]
    response = render(request, "tasks/partials/task_list.html", {"tasks": tasks})
    response["HX-Trigger"] = "resetForm"
    return response


@require_http_methods(["GET"])
def edit_form(request, task_id):
    try:
        col = get_tasks_collection()
        task = col.find_one({"_id": ObjectId(task_id)})
        if not task:
            return HttpResponse("Task not found", status=404)
        task = serialize_task(task)
        return render(request, "tasks/partials/edit_form.html", {"task": task})
    except InvalidId:
        return HttpResponse("Invalid ID", status=400)


@require_http_methods(["POST"])
def update_task(request, task_id):
    title = request.POST.get("title", "").strip()
    description = request.POST.get("description", "").strip()
    completed = request.POST.get("completed") == "on"

    errors = []
    if len(title) < 3:
        errors.append("Title must be at least 3 characters.")
    if len(title) > 120:
        errors.append("Title must be at most 120 characters.")

    if errors:
        return render(request, "tasks/partials/edit_form.html", {
            "errors": errors,
            "task": {"id": task_id, "title": title, "description": description, "completed": completed}
        })

    try:
        col = get_tasks_collection()
        col.update_one(
            {"_id": ObjectId(task_id)},
            {"$set": {"title": title, "description": description, "completed": completed}}
        )
        tasks = [serialize_task(t) for t in col.find().sort("created_at", -1)]
        return render(request, "tasks/partials/task_list.html", {"tasks": tasks})
    except InvalidId:
        return HttpResponse("Invalid ID", status=400)


@require_http_methods(["POST"])
def delete_task(request, task_id):
    try:
        col = get_tasks_collection()
        col.delete_one({"_id": ObjectId(task_id)})
        tasks = [serialize_task(t) for t in col.find().sort("created_at", -1)]
        return render(request, "tasks/partials/task_list.html", {"tasks": tasks})
    except InvalidId:
        return HttpResponse("Invalid ID", status=400)


@require_http_methods(["POST"])
def toggle_task(request, task_id):
    try:
        col = get_tasks_collection()
        task = col.find_one({"_id": ObjectId(task_id)})
        if not task:
            return HttpResponse("Not found", status=404)
        col.update_one(
            {"_id": ObjectId(task_id)},
            {"$set": {"completed": not task["completed"]}}
        )
        tasks = [serialize_task(t) for t in col.find().sort("created_at", -1)]
        return render(request, "tasks/partials/task_list.html", {"tasks": tasks})
    except InvalidId:
        return HttpResponse("Invalid ID", status=400)
