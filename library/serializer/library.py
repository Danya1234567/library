from rest_framework import serializers

from library.models import Library, Book, City, Shift, PaymentType, LibraryBook


class LibrarySerializer(serializers.ModelSerializer):
    book=serializers.SlugRelatedField(slug_field='name',queryset=Book.objects.all(),many=True)
    city=serializers.SlugRelatedField(slug_field='name',queryset=City.objects.all(),many=True)
    shift=serializers.SlugRelatedField(slug_field='name',queryset=Shift.objects.all(),many=True)
    payment_type=serializers.SlugRelatedField(slug_field='name',queryset=PaymentType.objects.all(),many=True)
    class Meta:
        model = Library
        fields = '__all__'

class LibraryWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Library
        fields=['id','name','address','area','branch','book','city','shift','payment_type']
    def to_representation(self, instance):
        return LibrarySerializer(instance,context=self.context).data


class LibraryBookSerializer(serializers.ModelSerializer):
    book=serializers.SlugRelatedField(slug_field='name',queryset=Book.objects.all())
    library=serializers.SlugRelatedField(slug_field='name',queryset=Library.objects.all())
    class Meta:
        model = LibraryBook
        fields = '__all__'

class LibraryBookCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = LibraryBook
        fields = ['book','library','quantity']

    def to_representation(self, instance):
        return LibraryBookSerializer(instance,context=self.context).data

    def validate(self, data):
        if LibraryBook.objects.filter(book=data['book'], library=data['library']).exists():
            raise serializers.ValidationError('Its already exists')