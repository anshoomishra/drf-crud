from django.contrib import admin
from .models import BookRental

@admin.register(BookRental)
class BookRentalAdmin(admin.ModelAdmin):
    list_display = ['id', 'book', 'user', 'rental_date', 'due_date', 'status', 'fine_amount']
    list_filter = ['status', 'rental_date', 'due_date']
    search_fields = ['book__title', 'user__username']
    fieldsets = (
        ('Rental Info', {'fields': ('book', 'user')}),
        ('Dates', {'fields': ('rental_date', 'due_date', 'return_date')}),
        ('Status', {'fields': ('status', 'fine_amount')}),
        ('Notes', {'fields': ('notes',)}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
    readonly_fields = ('rental_date', 'created_at', 'updated_at')
