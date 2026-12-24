from rest_framework import routers

from library.views import CountryViewSet, CityViewSet, PublisherViewSet, ShiftViewSet, CompanySupplierViewSet, \
    PaymentTypeViewSet, CategoryViewSet, GenreViewSet, AuthorViewSet, BookViewSet, LibraryViewSet, LibraryBookViewSet, \
    PaymentViewSet, ChillZoneViewSet, ChillZoneBookingViewSet, ProductViewSet, OrderViewSet, RentViewSet

router = routers.DefaultRouter()
router.register('countries', CountryViewSet,basename='country')
router.register('cities', CityViewSet,basename='city')
router.register('publishers', PublisherViewSet,basename='publisher')
router.register('shifts', ShiftViewSet,basename='shift')
router.register('suppliers', CompanySupplierViewSet,basename='supplier')
router.register('payment_types', PaymentTypeViewSet,basename='payment_type')
router.register('categories',CategoryViewSet,basename='category')
router.register('genres',GenreViewSet,basename='genre')
router.register('authors',AuthorViewSet,basename='author')
router.register('books',BookViewSet,basename='book')
router.register('libraries',LibraryViewSet,basename='library')
router.register('library_books',LibraryBookViewSet,basename='library_book')
router.register('payments',PaymentViewSet,basename='payment')
router.register('chill_zones',ChillZoneViewSet,basename='chill_zone')
router.register('chill_zone_bookings',ChillZoneBookingViewSet,basename='chill_zone_booking')
router.register('product',ProductViewSet,basename='product')
router.register('orders',OrderViewSet,basename='order')
router.register('rents',RentViewSet,basename='rent')
urlpatterns = router.urls