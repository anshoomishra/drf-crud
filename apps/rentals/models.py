from django.db import models
from django.utils import timezone
from datetime import timedelta
from apps.users.models import User
from apps.books.models import Book

class BookRental(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('returned', 'Returned'),
        ('overdue', 'Overdue'),
    ]
    
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='rentals')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='book_rentals')
    rental_date = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField()
    return_date = models.DateTimeField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    fine_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Book Rental'
        verbose_name_plural = 'Book Rentals'
        ordering = ['-rental_date']
    
    def __str__(self):
        return f"{self.user.username} - {self.book.title}"
    
    def save(self, *args, **kwargs):
        if not self.due_date:
            self.due_date = timezone.now() + timedelta(days=14)
        
        # Check if overdue
        if self.status == 'active' and timezone.now() > self.due_date:
            self.status = 'overdue'
            # Calculate fine: 1 unit per day overdue
            days_overdue = (timezone.now() - self.due_date).days
            self.fine_amount = days_overdue * 1
        
        super().save(*args, **kwargs)
