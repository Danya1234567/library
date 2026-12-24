from rest_framework import serializers

from library.models import PaymentType, Payment


class PaymentSerializer(serializers.ModelSerializer):
    payment_type=serializers.SlugRelatedField(slug_field='name',queryset=PaymentType.objects.all())
    class Meta:
        model = Payment
        fields='__all__'