from django.db import transaction
from django.db.models import F
from rest_framework import serializers

from library.models import Book, Library, Rent
from users.models import User


class BookMiniSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields=('id','name','isbn','rented_times','rented_per_day_price','price','total_rented','available_copies')

class LibraryMiniSerializer(serializers.ModelSerializer):
    city=serializers.StringRelatedField(read_only=True)
    shift=serializers.StringRelatedField(read_only=True,many=True)
    class Meta:
        model = Library
        fields=('id','name','address','city','shift')

class UserMiniSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields=('id','name','email','phone_number')

class RentSerializer(serializers.ModelSerializer):
    book=BookMiniSerializer(read_only=True)
    library=LibraryMiniSerializer(read_only=True)
    user=UserMiniSerializer(read_only=True)
    class Meta:
        model = Rent
        fields='__all__'

class RentWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rent
        fields = ('library', 'start_date', 'end_date', 'borrow_type', 'books')

    def validate(self, data):
        start_date=data.get('start_date',getattr(self.instance,'start_date',None))
        end_date=data.get('end_date',getattr(self.instance,'end_date',None))
        if start_date is not None and end_date is not None and start_date > end_date:
            raise serializers.ValidationError({'end_date':'Дата окончания не может быть раньше даты начала.'})

        books=data.get('books')
        if not books:
            raise serializers.ValidationError({'books':'Выберете хотя бы одну книгу'})

        errors=[]
        for book in books:
            if not book.is_allowed:
                errors.append(f'"{book.name}" недоступна в данный момент')
            elif book.available_copies < 1:
                errors.append(f'"{book.name}" нет в наличии')
        if errors:
            raise serializers.ValidationError(errors)

    def create(self, data):
        books=data.pop('books')
        is_rent=data['borrow_type']=='Rent book'
        with transaction.atomic():
            rent=Rent.objects.create(**data)
            for book in books:
                changes = {'available_copies': F('available_copies') - 1}
                if is_rent:
                    changes['rented_times'] = F('rented_times') + 1
                    changes['total_rented'] = F('total_rented') + 1
                updates = Book.objects.filter(pk=book.pk, available_copies__gt=0).update(**changes)
                if not updates:
                    raise serializers.ValidationError({'books':f'{book.name}: свободных копий нет'})
            rent.books.set(books)
        return rent