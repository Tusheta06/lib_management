from django.contrib import admin
from .models import Book, MemberProfile, BorrowRecord

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'isbn', 'total_copies', 'available_copies', 'shelf_location')
    list_filter = ('category', 'publication_year')
    search_fields = ('title', 'author', 'isbn')
    ordering = ('title',)

@admin.register(MemberProfile)
class MemberProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'student_id', 'department', 'phone', 'joined_date')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'student_id', 'department')

@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ('book', 'user', 'issued_date', 'due_date', 'returned_date', 'status', 'is_overdue')
    list_filter = ('status', 'issued_date', 'due_date')
    search_fields = ('book__title', 'user__username', 'user__first_name', 'user__last_name')
    ordering = ('-issued_date',)
