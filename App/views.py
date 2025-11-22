from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response

class Test(APIView):
    def get(self, request):
        return Response({"msg": "Hello World!!"}, status=status.HTTP_200_OK)