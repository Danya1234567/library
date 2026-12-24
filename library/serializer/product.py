from rest_framework import serializers
from rest_framework.serializers import ModelSerializer

from library.models import Category, CompanySupplier, Product


class ProductSerializer(ModelSerializer):
    category=serializers.SlugRelatedField(slug_field='name',queryset=Category.objects.all(),many=True)
    company_supplier=serializers.SlugRelatedField(slug_field='name',queryset=CompanySupplier.objects.all(),many=True)

    class Meta:
        model=Product
        fields='__all__'

class ProductWriteSerializer(ModelSerializer):
    class Meta:
        model=Product
        fields=('name','price','quantity','is_available','image_url')
        read_only_fields=('company_supplier','category')

    def to_representation(self, instance):
        return ProductSerializer(instance, context=self.context).data