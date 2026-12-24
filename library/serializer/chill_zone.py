from rest_framework import serializers

from library.models import Library, ChillZone, PaymentType, Payment, ChillZoneBooking
from users.models import User


class ChillZoneSerializer(serializers.Serializer):
    payment_type = serializers.SlugRelatedField(slug_field='name',queryset=PaymentType.objects.all())
    library=serializers.SlugRelatedField(slug_field='name',queryset=Library.objects.all())
    class Meta:
        model = ChillZone
        fields = '__all__'

class ChillZoneWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChillZone
        fields = ['id','branch','capacity','free_seats','is_active','area','image_url','price_per_one_seats','payment_type','library']

    def to_representation(self, instance):
        return ChillZoneSerializer(instance,context=self.context).data

    def validate(self,data):
        capacity=data.get('capacity',getattr(self.instance,'capacity',None))
        free_seats=data.get('free_seats',getattr(self.instance,'free_seats',None))
        if capacity is not None and free_seats is not None:
            if free_seats>capacity:
                raise serializers.ValidationError({'free_seats':'Not enough seats'})
        return data

class UserMiniSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields=['id','username','email','phone_number']

class ChillZoneBookingSerializer(serializers.ModelSerializer):
    user=UserMiniSerializer(read_only=True)
    chill_zone=serializers.SlugRelatedField(slug_field='name',queryset=ChillZone.objects.all())
    payment=serializers.SlugRelatedField(slug_field='name',queryset=Payment.objects.all())
    class Meta:
        model = ChillZoneBooking
        fields = '__all__'

class ChillZoneBookingWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChillZoneBooking
        fields = ['chill_zone', 'seats', 'payment']

    def to_representation(self, instance):
        return ChillZoneBookingSerializer(instance,context=self.context).data

    def validate(self,data):
        errors={}
        seats = data.get('seats', getattr(self.instance, 'seats', None))
        chill_zone=data.get('chill_zone',getattr(self.instance,'chill_zone',None))
        if seats < 1:
            errors['seats']='Minimum 1 seats'
        if not chill_zone.is_active:
            errors['chill_zone']='Chill zone is not active'
        return data