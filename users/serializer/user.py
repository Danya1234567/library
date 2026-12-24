from rest_framework import serializers

from users.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields='__all__'

class UserWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields=('username','email','name','surname','phone_number','about_me','date_of_birth','link1','link2','link3')