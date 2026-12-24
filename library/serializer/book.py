from rest_framework import serializers as s

from library.models import Genre, Book


class BookSerializer(s.ModelSerializer):
    genres=s.SlugRelatedField(queryset=Genre.objects.all(),slug_field='name',many=True)
    is_available=s.BooleanField(read_only=True)
    class Meta:
        model = Book
        fields='__all__'

class BookWriteSerializer(s.ModelSerializer):
    class Meta:
        model = Book
        fields=['id', 'name', 'cover', 'isbn', 'cover_image', 'release_date',
            'original_language', 'pages', 'rented_per_day_price', 'price',
            'is_allowed', 'available_copies', 'author', 'genre',]
    def to_representation(self, instance):
        return BookSerializer(instance,context=self.context).data