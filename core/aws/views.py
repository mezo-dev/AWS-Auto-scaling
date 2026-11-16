from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(http_method_names=["GET"])
def health_chech(request):
    return Response({"status": status.HTTP_200_OK}, status=status.HTTP_200_OK)
