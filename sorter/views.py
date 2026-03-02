from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import WebhookSerializer


class SortCharactersWebhook(APIView):
    """
    POST endpoint:
    Receives: {"data": "example"}
    Returns: {"word": ["a","e","e","l","m","p","x"]}
    """

    def post(self, request):
        serializer = WebhookSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        data_string = serializer.validated_data["data"]

        # Convert to array of characters, sort alphabetically
        sorted_chars = sorted(list(data_string))

        return Response({"word": sorted_chars}, status=status.HTTP_200_OK)