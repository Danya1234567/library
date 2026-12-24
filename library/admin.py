from django.contrib import admin

from library.models import Country, Shift, PaymentType, City, CompanySupplier, Publisher, Category, Genre, Book, Author, \
    Library, LibraryBook, Payment, ChillZone, ChillZoneBooking, Product, Order, Rent

# Register your models here.


admin.site.register(Country)
admin.site.register(Shift)
admin.site.register(PaymentType)
admin.site.register(City)
admin.site.register(CompanySupplier)
admin.site.register(Publisher)
admin.site.register(Category)
admin.site.register(Genre)
admin.site.register(Book)
admin.site.register(Author)
admin.site.register(Library)
admin.site.register(LibraryBook)
admin.site.register(Payment)
admin.site.register(ChillZone)
admin.site.register(ChillZoneBooking)
admin.site.register(Product)
admin.site.register(Order)
admin.site.register(Rent)