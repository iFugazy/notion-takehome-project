from rest_framework import serializers

from ticket_api.app.users import models

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.User
        fields = '__all__'