from rest_framework import serializers

from users.models import User


class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,help_text="Пароль")
    password2=serializers.CharField(write_only=True,help_text="Подтверждение пароля")
    class Meta:
        model = User
        fields = ('username','email','password','password2')

    def validate(self,data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError({'password2':'Пароли не совпадают'})
        return data
    
    def create(self, validated_data):
        validated_data.pop('password2')
        return User.objects.create_user(**validated_data)