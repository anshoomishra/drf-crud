from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'isbn', 'library', 'category', 'available_copies', 'is_available', 'created_at']
    list_filter = ['category', 'is_available', 'library', 'created_at']
    search_fields = ['title', 'author', 'isbn']
    fieldsets = (
        ('Basic Info', {'fields': ('library', 'title', 'author', 'isbn')}),
        ('Details', {'fields': ('description', 'category', 'published_year')}),
        ('Inventory', {'fields': ('total_copies', 'available_copies', 'is_available')}),
        ('Media', {'fields': ('cover_image',)}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
    readonly_fields = ('created_at', 'updated_at')
