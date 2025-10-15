from django.contrib import admin
from .models import Book, Author, Publisher, Category

# Register your models here.

class BookAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "publisher", "is_available"]
    search_fields = ["title", "describtion", "author"]
    list_filter = ["author", "category", "publisher"]
    list_editable = ["is_available"]

admin.site.register(Book, BookAdmin)

admin.site.register(Author)

admin.site.register(Publisher)

admin.site.register(Category)