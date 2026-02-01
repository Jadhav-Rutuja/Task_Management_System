from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Task
from .serializers import TaskSerializer
from django.http import HttpResponse
from mongoengine import DoesNotExist
from bson import ObjectId


def home(request):
    return HttpResponse("Task Manager API is running 🚀")


class TaskListCreateView(APIView):
    """List all tasks for logged-in user or create a new task"""

    def get(self, request):
        # Get user_id from request
        user_id = request.GET.get('user_id') or request.headers.get('X-User-ID')
        
        if not user_id:
            return Response(
                {"error": "user_id is required"},
                status=400
            )
        
        # Fetch tasks
        tasks = Task.objects(user_id=user_id).all()
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)

    def post(self, request):
        # Get user_id from request
        user_id = request.data.get('user_id') or request.headers.get('X-User-ID')
        
        if not user_id:
            return Response(
                {"error": "user_id is required"},
                status=400
            )
        
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            # Add user_id to validated data
            data = serializer.validated_data
            data['user_id'] = user_id
            
            task = Task(**data)
            task.save()
            return Response(
                {"message": "Task created", "id": str(task.id)},
                status=201
            )
        return Response(serializer.errors, status=400)


class TaskUpdateDeleteView(APIView):
    """Retrieve, update, or delete a specific task"""

    def get(self, request, task_id):
        user_id = request.GET.get('user_id') or request.headers.get('X-User-ID')
        
        if not user_id:
            return Response(
                {"error": "user_id is required"},
                status=400
            )
        
        try:
            task = Task.objects.get(id=ObjectId(task_id))
            
            # Check tasks for specific user
            if task.user_id != user_id:
                return Response(
                    {"error": "Task not found or access denied"},
                    status=403
                )
            
            serializer = TaskSerializer(task)
            return Response(serializer.data)
        except DoesNotExist:
            return Response({"error": "Task not found"}, status=404)

    def put(self, request, task_id):
        user_id = request.data.get('user_id') or request.headers.get('X-User-ID')
        
        if not user_id:
            return Response(
                {"error": "user_id is required"},
                status=400
            )
        
        try:
            task = Task.objects.get(id=ObjectId(task_id))
            
            # Check tasks for specific user
            if task.user_id != user_id:
                return Response(
                    {"error": "Task not found or access denied"},
                    status=403
                )
            
            serializer = TaskSerializer(data=request.data, partial=True)
            if serializer.is_valid():
                for key, value in serializer.validated_data.items():
                    if key != 'user_id': 
                        setattr(task, key, value)
                task.save()
                return Response({"message": "Task updated"})
            return Response(serializer.errors, status=400)
        except DoesNotExist:
            return Response({"error": "Task not found"}, status=404)

    def delete(self, request, task_id):
        user_id = request.GET.get('user_id') or request.headers.get('X-User-ID')
        
        if not user_id:
            return Response(
                {"error": "user_id is required"},
                status=400
            )
        
        try:
            task = Task.objects.get(id=ObjectId(task_id))
            
            # Check tasks for specific user
            if task.user_id != user_id:
                return Response(
                    {"error": "Task not found or access denied"},
                    status=403
                )
            
            task.delete()
            return Response({"message": "Task deleted"})
        except DoesNotExist:
            return Response({"error": "Task not found"}, status=404)