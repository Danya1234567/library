from rest_framework import serializers

from library.models import Shift
from users.models import Employee, User


class UserMiniSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields=('id','name','email','phone_number')

class ShiftSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shift
        fields=('name_of_shift','start_hours','end_hours')

class EmployeeSerializer(serializers.ModelSerializer):
    user= UserMiniSerializer(read_only=True)
    shift = ShiftSerializer(read_only=True)
    library=serializers.SlugRelatedField(read_only=True,slug_field='branch')
    class Meta:
        model = Employee
        fields = '__all__'

class EmployeeWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ('user','age','salary','position','shift','library')

    def to_representation(self, instance):
        return EmployeeSerializer(instance,context=self.context).data