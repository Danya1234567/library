from django.contrib import auth
from django.db import models as m
from django.db.models import Q, F

from users.models import User, Employee


# Create your models here.

class Country(m.Model):
    name = m.CharField(max_length=100, unique=True)
    iso_country = m.CharField(max_length=5)

    def __str__(self):
        return self.name


class City(m.Model):
    name = m.CharField(max_length=100, unique=True)
    country = m.ForeignKey(Country, on_delete=m.CASCADE)

    def __str__(self):
        return self.name


class Publisher(m.Model):
    name = m.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Shift(m.Model):
    name_of_shift = m.CharField(max_length=100)
    start_hours = m.TimeField()
    end_hours = m.TimeField()

    def __str__(self):
        return self.name_of_shift


class CompanySupplier(m.Model):
    name = m.CharField(max_length=100)
    about_company = m.TextField()
    email = m.EmailField(null=True)
    tel_number = m.CharField(max_length=20)

    def __str__(self):
        return self.name


class Position(m.Model):
    name_of_position = m.CharField(max_length=100)

    def __str__(self):
        return self.name_of_position


class PaymentType(m.Model):
    name = m.CharField(max_length=100)
    is_active = m.BooleanField(default=True)

    def __str__(self):
        return self.name


class Category(m.Model):
    name = m.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Genre(m.Model):
    name = m.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Author(m.Model):
    name = m.CharField(max_length=100)
    about_author = m.TextField()
    GENDER = (('Female', 'Female'), ('Male', 'Male'))
    gender = m.CharField(choices=GENDER, default='Male')
    country = m.CharField(max_length=100)
    date_of_birth = m.DateField()
    date_of_death = m.DateField(null=True)
    image_url = m.URLField(
        default='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSTHbkCxJVNgrDw_uwAo2rSlsSIkt_JNBJTkYlcWj8L-g&s=10')

    def __str__(self):
        return self.name


class Book(m.Model):
    COVER_CHOICES = (('hard cover', 'hard cover'), ('paperback cover', 'paperback cover'))
    name = m.CharField(max_length=100)
    cover = m.CharField(max_length=100, choices=COVER_CHOICES, default='hard cover')
    isbn = m.CharField(max_length=15)
    cover_image = m.URLField(
        default='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTzURSTsybo4zpHdgxqnpgWdG_1m7BoSy2_Nc-XVaZTAw&s=10',
        null=True, blank=True)
    release_date = m.DateTimeField()
    original_language = m.CharField(max_length=100)
    pages = m.SmallIntegerField()
    rented_times = m.PositiveIntegerField()
    rented_per_day_price = m.DecimalField(max_digits=10, decimal_places=2)
    price = m.DecimalField(max_digits=10, decimal_places=2)
    is_allowed = m.BooleanField(default=True)
    total_rented = m.PositiveIntegerField(default=0)
    available_copies = m.PositiveIntegerField(default=1)
    author = m.ManyToManyField(Author, blank=True, related_name='books')
    genre = m.ManyToManyField(Genre, blank=True, related_name='books')

    @property
    def is_available(self):
        return self.available_copies > 0

    def __str__(self):
        return self.name


class Library(m.Model):
    name = m.CharField(max_length=100, unique=True)
    address = m.TextField()
    area = m.SmallIntegerField()
    branch = m.CharField(max_length=100)
    book = m.ManyToManyField(Book, blank=True, related_name='libraries', help_text='Какие книги имеются в библиотеке')
    city = m.ManyToManyField(City, blank=False, related_name='libraries',help_text='В каком городе расположена библиотека')
    shift = m.ManyToManyField(Shift, blank=False, related_name='libraries', help_text='Какие смены там есть')
    payment_type = m.ManyToManyField(PaymentType, blank=True, related_name='libraries', help_text='Какие типы оплат')

    def __str__(self):
        return f'{self.name} - {self.branch}'


class LibraryBook(m.Model):
    book = m.ForeignKey(Book, on_delete=m.CASCADE)
    library = m.ForeignKey(Library, on_delete=m.CASCADE)
    quantity = m.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ('book', 'library')

    def __str__(self):
        return f'{self.book} - {self.library}'

class Payment(m.Model):
    price= m.DecimalField(max_digits=10, decimal_places=2,null=False)
    is_success = m.BooleanField(default=False)
    payment_type =m.ForeignKey(PaymentType, on_delete=m.PROTECT)

    def __str__(self):
        return f'{self.price} - {self.is_success}'

class ChillZone(m.Model):
    name=m.CharField(max_length=100)
    branch=m.CharField(max_length=100)
    capacity=m.PositiveIntegerField(default=20)
    free_seats = m.PositiveIntegerField(default=0)
    is_active = m.BooleanField(default=True)
    area=m.SmallIntegerField()
    image_url = m.URLField(default='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSUy6UZ3h1ngtmVfa9EskEiDRVhGBS2X3KzCOXlNO6AQA&s=10')
    price_per_one_seats=m.DecimalField(max_digits=10, decimal_places=2)
    payment_type = m.ForeignKey(PaymentType, on_delete=m.PROTECT)
    library = m.ForeignKey(Library, on_delete=m.CASCADE)

    class Meta:
        constraints = [m.CheckConstraint(condition=Q(free_seats__lte=F('capacity')),name='chill_zone_free_seats_lte_capacity')]

    def __str__(self):
        return self.name

class ChillZoneBooking(m.Model):
    user=m.ForeignKey(User, on_delete=m.SET_NULL,null=True,blank=True)
    chill_zone=m.ForeignKey(ChillZone, on_delete=m.SET_NULL,null=True,blank=True)
    seats = m.PositiveIntegerField(default=1,help_text='Забронированные места (Минимальное количество: 1)')
    payment=m.OneToOneField(Payment, on_delete=m.PROTECT,null=False,blank=False)
    created_at = m.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [m.CheckConstraint(condition=Q(seats__gte=1),name='chill_zone_booking_seats_gte')]
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user} - {self.chill_zone}'

class Product(m.Model):
    name=m.CharField(max_length=100, unique=True)
    price = m.DecimalField(max_digits=10, decimal_places=2,null=False)
    quantity = m.PositiveIntegerField(default=0)
    is_available = m.BooleanField(default=True,help_text='Доступен ли товар')
    image_url=m.URLField(default='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS5I8QUh9Bm-zf5snf7HPe2xp5il6TW8s7gT-NSThiKqQ&s=10')
    category=m.ManyToManyField(Category,blank=True)
    company_supplier = m.ManyToManyField(CompanySupplier,blank=True)

    def __str__(self):
        return self.name

class Order(m.Model):
    product=m.ManyToManyField(Product,blank=True)
    user=m.ForeignKey(User, on_delete=m.SET_NULL,null=True,blank=True)
    employee = m.ForeignKey(Employee, on_delete=m.SET_NULL,null=True,blank=True)
    payment=m.OneToOneField(Payment, on_delete=m.PROTECT,null=True,blank=True)
    payment_type=m.ForeignKey(PaymentType, on_delete=m.PROTECT,null=True,blank=True)
    created_at = m.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}`s order'

class Rent(m.Model):
    TYPE_OF_BORROW=(('Rent book','Rent book'),('Buy book','Buy book'))
    user=m.ForeignKey(User, on_delete=m.SET_NULL,null=True,blank=True)
    library = m.ForeignKey(Library, on_delete=m.SET_NULL,null=True,blank=True)
    start_date=m.DateField()
    end_date=m.DateField()
    returned_at = m.DateTimeField(null=True, blank=True)
    borrow_type=m.CharField(choices=TYPE_OF_BORROW,default='Rent book',max_length=100)
    created_at = m.DateTimeField(auto_now_add=True,help_text='Дата когда создания Rent/Buy')
    books=m.ManyToManyField(Book,blank=True)

    class Meta:
        constraints = [m.CheckConstraint(condition=Q(end_date__gt=F('start_date')),name='borrow_book_end_date')]
        ordering = ['created_at']
