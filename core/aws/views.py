from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Tasks
from .serializers import TaskSerializer


@api_view(http_method_names=["GET"])
def health_chech_view(request):
    return Response({"status": status.HTTP_200_OK}, status=status.HTTP_200_OK)


@api_view(http_method_names=["GET"])
def list_tasks_view(request):
    tasks = Tasks.objects.all()
    serializer = TaskSerializer(tasks, many=Tasks).data
    return Response({"Tasks": serializer}, status=status.HTTP_200_OK)
