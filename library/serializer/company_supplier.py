from rest_framework import serializers

from library.models import  CompanySupplier


class CompanySupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model=CompanySupplier
        fields='__all__'