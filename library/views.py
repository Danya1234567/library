from rest_framework import mixins, viewsets
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet

from library.models import Country, City, Publisher, Shift, PaymentType, CompanySupplier, Category, Genre, Book, Author, \
    Library, LibraryBook, Payment, ChillZone, ChillZoneBooking, Product, Order, Rent
from library.pagination import Pagination
from library.serializer.author import AuthorSerializer
from library.serializer.book import BookSerializer, BookWriteSerializer
from library.serializer.category import CategorySerializer
from library.serializer.chill_zone import ChillZoneSerializer, ChillZoneWriteSerializer, ChillZoneBookingSerializer, \
    ChillZoneBookingWriteSerializer
from library.serializer.city import CitySerializer
from library.serializer.company_supplier import CompanySupplierSerializer
from library.serializer.country import CountrySerializer
from library.serializer.genre import GenreSerializer
from library.serializer.library import LibrarySerializer, LibraryWriteSerializer, LibraryBookSerializer, \
    LibraryBookCreateSerializer
from library.serializer.order import OrderSerializer, OrderWriteSerializer
from library.serializer.payment import PaymentSerializer
from library.serializer.payment_type import PaymentTypeSerializer
from library.serializer.product import ProductSerializer, ProductWriteSerializer
from library.serializer.publisher import PublisherSerializer
from library.serializer.rent import RentSerializer, RentWriteSerializer
from library.serializer.shift import ShiftSerializer


# Create your views here.

class CountryViewSet(ModelViewSet):
    queryset = Country.objects.all()
    serializer_class = CountrySerializer
    pagination_class = Pagination


class CityViewSet(ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializer
    pagination_class = Pagination


class PublisherViewSet(ModelViewSet):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer
    pagination_class = Pagination


class ShiftViewSet(ModelViewSet):
    queryset = Shift.objects.all()
    serializer_class = ShiftSerializer
    pagination_class = Pagination


class CompanySupplierViewSet(ModelViewSet):
    queryset = CompanySupplier.objects.all()
    serializer_class = CompanySupplierSerializer
    pagination_class = Pagination


class PaymentTypeViewSet(ModelViewSet):
    queryset = PaymentType.objects.all()
    serializer_class = PaymentTypeSerializer
    pagination_class = Pagination


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    pagination_class = Pagination


class GenreViewSet(ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    pagination_class = Pagination


class AuthorViewSet(ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    pagination_class = Pagination


class BookViewSet(ModelViewSet):
    queryset = Book.objects.prefetch_related('genre', 'author')
    serializer_class = BookSerializer
    pagination_class = Pagination

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return BookWriteSerializer
        return super().get_serializer_class()

class LibraryViewSet(ModelViewSet):
    queryset = Library.objects.prefetch_related('book', 'city', 'shift', 'payment_type').order_by('-id')
    serializer_class = LibrarySerializer
    pagination_class = Pagination

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return LibraryWriteSerializer
        return super().get_serializer_class()

class LibraryBookViewSet(ModelViewSet):
    queryset = LibraryBook.objects.select_related('library','book')
    serializer_class = LibraryBookSerializer
    pagination_class = Pagination

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return LibraryBookCreateSerializer
        return super().get_serializer_class()

class PaymentViewSet(ReadOnlyModelViewSet):
    queryset = Payment.objects.select_related('payment_type')
    serializer_class = PaymentSerializer
    pagination_class = Pagination
    permission_classes = [IsAdminUser]

class ChillZoneViewSet(ModelViewSet):
    queryset = ChillZone.objects.select_related('payment_type','library')
    serializer_class = ChillZoneSerializer
    pagination_class = Pagination
    
    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return ChillZoneWriteSerializer
        return super().get_serializer_class()

class ChillZoneBookingViewSet(ModelViewSet):
    queryset = ChillZoneBooking.objects.select_related('user','chill_zone','payment').order_by('-created_at')
    serializer_class = ChillZoneBookingSerializer
    pagination_class = Pagination

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return ChillZoneBookingWriteSerializer
        return super().get_serializer_class()

    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        if user.is_staff:
            return qs
        return qs.filter(user=user)

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.prefetch_related('category','company_supplier')
    serializer_class = ProductSerializer
    pagination_class = Pagination

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return ProductWriteSerializer
        return super().get_serializer_class()

class OrderViewSet(ModelViewSet):
    queryset = Order.objects.prefetch_related('user','product','employee','payment_type','payment').order_by('-created_at')
    serializer_class = OrderSerializer
    pagination_class = Pagination

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return OrderWriteSerializer
        return super().get_serializer_class()

    def get_queryset(self):
        qs=super().get_queryset()
        user = self.request.user
        if user.is_staff:
            return qs
        return qs.filter(user=user)

class RentViewSet(mixins.CreateModelMixin,mixins.ListModelMixin,mixins.RetrieveModelMixin,viewsets.GenericViewSet):
    queryset = Rent.objects.select_related('user','library').prefetch_related('book')
    serializer_class = RentSerializer
    pagination_class = Pagination
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return RentWriteSerializer
        return super().get_serializer_class()

    def get_queryset(self):
        qs=super().get_queryset()
        user = self.request.user
        if user.is_staff:
            return qs
        return qs.filter(user=user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
