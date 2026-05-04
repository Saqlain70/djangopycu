from datetime import datetime, timezone
from bson import ObjectId
from bson.errors import InvalidId
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .db import get_tasks_collection
from .serializers import TaskSerializer, TaskUpdateSerializer


def serialize_task(task):
    """Convert MongoDB document to JSON-serializable dict."""
    return {
        "_id": str(task["_id"]),
        "title": task.get("title", ""),
        "description": task.get("description", ""),
        "completed": task.get("completed", False),
        "createdAt": task.get("createdAt", datetime.now(timezone.utc)).isoformat(),
        "updatedAt": task.get("updatedAt", datetime.now(timezone.utc)).isoformat(),
    }


def get_object_id(pk):
    try:
        return ObjectId(pk)
    except (InvalidId, TypeError):
        return None


@api_view(["GET", "POST"])
def task_list(request):
    collection = get_tasks_collection()

    if request.method == "GET":
        tasks = list(collection.find().sort("createdAt", -1))
        return Response({
            "success": True,
            "count": len(tasks),
            "data": [serialize_task(t) for t in tasks]
        })

    if request.method == "POST":
        serializer = TaskSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({
                "success": False,
                "message": "Validation failed",
                "errors": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

        now = datetime.now(timezone.utc)
        task_data = {
            **serializer.validated_data,
            "createdAt": now,
            "updatedAt": now,
        }
        result = collection.insert_one(task_data)
        task = collection.find_one({"_id": result.inserted_id})
        return Response({
            "success": True,
            "data": serialize_task(task)
        }, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "DELETE"])
def task_detail(request, pk):
    collection = get_tasks_collection()
    oid = get_object_id(pk)

    if not oid:
        return Response({
            "success": False,
            "message": "Invalid task id"
        }, status=status.HTTP_400_BAD_REQUEST)

    task = collection.find_one({"_id": oid})
    if not task:
        return Response({
            "success": False,
            "message": "Task not found"
        }, status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        return Response({"success": True, "data": serialize_task(task)})

    if request.method == "PUT":
        serializer = TaskUpdateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({
                "success": False,
                "message": "Validation failed",
                "errors": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

        update_data = {**serializer.validated_data, "updatedAt": datetime.now(timezone.utc)}
        collection.update_one({"_id": oid}, {"$set": update_data})
        updated = collection.find_one({"_id": oid})
        return Response({"success": True, "data": serialize_task(updated)})

    if request.method == "DELETE":
        collection.delete_one({"_id": oid})
        return Response({"success": True, "message": "Task deleted successfully"})
