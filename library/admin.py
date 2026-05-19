from django.contrib import admin
from .models import Author, AuthorProfile, Category, Publisher, Book, Member, DefaultLibrary, Borrow

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'birth_date', 'country')
    search_fields = ('first_name', 'last_name')

@admin.register(AuthorProfile)
class AuthorProfileAdmin(admin.ModelAdmin):
    list_display = ('author', 'email', 'website')

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_year', 'price')
    list_filter = ('published_year', 'categories')
    search_fields = ('title', 'author__first_name')

@admin.register(Borrow)
class BorrowAdmin(admin.ModelAdmin):
    list_display = ('book', 'member', 'borrow_date', 'return_date', 'get_return_status')
    list_filter = ('borrow_date', 'library')

admin.site.register(Category)
admin.site.register(Publisher)
admin.site.register(Member)
admin.site.register(DefaultLibrary)