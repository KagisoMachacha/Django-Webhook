from rest_framework import serializers

class WebhookSerializer(serializers.Serializer):
    data = serializers.CharField(allow_blank=True)