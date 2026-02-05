from django.contrib import admin
from .models import Book, BorrowRecord

# Register your models here.

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'isbn', 'is_available', 'created_at']
    list_filter = ['is_available', 'created_at']
    search_fields = ['title', 'author', 'isbn']

@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ['user', 'book', 'borrow_date', 'return_date', 'is_returned']
    list_filter = ['is_returned', 'borrow_date']
    search_fields = ['user__username', 'book__title']
