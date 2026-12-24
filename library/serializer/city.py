from rest_framework import serializers

from library.models import City, Country


class CitySerializer(serializers.ModelSerializer):
    country=serializers.SlugRelatedField(queryset=Country.objects.all(),slug_field='name')
    class Meta:
        model = City
        fields = '__all__'