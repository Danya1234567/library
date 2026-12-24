from rest_framework import serializers

from library.models import Order, Product, Payment, PaymentType
from users.models import User, Employee


class UserMiniSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields=('username','email','phone_number')

class EmployeeMiniSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields=('user','position','shift')

class OrderSerializer(serializers.ModelSerializer):
    user = UserMiniSerializer(read_only=True)
    employee = EmployeeMiniSerializer(read_only=True)
    product=serializers.SlugRelatedField(slug_field='name',queryset=Product.objects.all())
    payment=serializers.SlugRelatedField(slug_field='name',queryset=Payment.objects.all())
    payment_type=serializers.SlugRelatedField(slug_field='name',queryset=PaymentType.objects.all())
    class Meta:
        model = Order
        fields='__all__'

class OrderWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields=('product','payment','payment_type','employee','created_at')